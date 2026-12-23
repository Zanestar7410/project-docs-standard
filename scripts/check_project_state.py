"""Read-only review of recorded task-pack inputs, evidence and downstream impact."""
from __future__ import annotations

import argparse
from collections import defaultdict, deque
from dataclasses import asdict, dataclass, field
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from typing import Iterator


@dataclass
class Reference:
    role: str
    ref: str
    line: int
    revision: str = ""
    target: str = ""
    target_revision: str = ""
    method: str = ""
    result: str = ""
    applies_to: str = ""


@dataclass
class Pack:
    path: str
    status: str = ""
    validity: str = ""
    criteria: list[str] = field(default_factory=list)
    references: list[Reference] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


def visible_lines(text: str) -> Iterator[tuple[int, str]]:
    """Ignore examples and template comments while keeping source line numbers."""
    fence = ""
    comment = False
    for number, line in enumerate(text.splitlines(), 1):
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}\s*", line):
                fence = ""
            continue
        if comment or line.lstrip().startswith("<!--"):
            comment = "-->" not in line
            continue
        match = re.match(r"^ {0,3}(\x60{3,}|~{3,})", line)
        if match:
            fence = match[1]
        elif line.strip():
            yield number, line.rstrip()


def parse_pack(path: str, text: str) -> Pack:
    pack = Pack(path)
    section = ""
    record = None
    roles = {"Depends On": "input", "Verified By": "evidence"}
    for n, line in visible_lines(text):
        if re.match(r"^#{1,2} ", line):
            section = line.partition(" ")[2] if line.startswith("## ") else ""
            record = None
        elif section == "Metadata":
            if line.startswith("- Status: "):
                pack.status = line[10:].strip()
            elif line.startswith("- Validity: "):
                pack.validity = line[12:].strip()
        elif section == "Acceptance Criteria" and line.startswith("- "):
            pack.criteria.append(line[2:])
        elif section in roles:
            if line.startswith("- Ref: ") and line[7:].strip():
                record = Reference(roles[section], line[7:].strip(), n)
                pack.references.append(record)
                continue
            fields = {"Revision": "revision", "For": "applies_to"}
            if section == "Verified By":
                fields.update({"Method": "method", "Result": "result", "Target": "target",
                               "Target Revision": "target_revision"})
            label, _, value = line.partition(": ")
            key = fields.get(label[2:]) if label.startswith("  ") else None
            if record and key and value.strip() and not getattr(record, key):
                setattr(record, key, value.strip())
            else:
                pack.errors.append(f"line {n}: malformed or duplicate field in {section}")
    for item in pack.references:
        if item.role == "evidence":
            if not item.method or item.result not in {"pass", "fail", "inconclusive"}:
                pack.errors.append(f"line {item.line}: missing method or invalid result")
            if item.target_revision and not item.target:
                pack.errors.append(f"line {item.line}: target revision without target")
    return pack


def entry(data: bytes, anchor: str) -> bytes:
    """Select an exact Markdown heading and its body up to the next peer or ancestor."""
    text = data.decode("utf-8-sig")
    start = end = level = 0
    for n, line in visible_lines(text):
        match = re.fullmatch(r"(#{1,6}) (.+)", line)
        if not match:
            continue
        if start and not end and len(match[1]) <= level:
            end = n
        if match[2] == anchor:
            if start:
                raise ValueError("ambiguous-entry")
            start, level = n, len(match[1])
    if not start:
        raise ValueError("missing-entry")
    return b"".join(data.splitlines(keepends=True)[start - 1:end - 1 if end else None])


def digest_file(path: Path, anchor: str) -> str:
    if anchor:
        return hashlib.sha256(entry(path.read_bytes(), anchor)).hexdigest()
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def git_matches(root: Path, name: str, anchor: str, commit: str, digest: str) -> bool:
    if not re.fullmatch("[0-9a-fA-F]{4,64}", commit):
        raise ValueError("invalid-git-id")

    def git(*args: str) -> bytes:
        return subprocess.run(
            ["git", "--no-replace-objects", *args], cwd=root, check=True,
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_OPTIONAL_LOCKS": "0"},
            capture_output=True, timeout=30,
        ).stdout

    oid = git("rev-parse", "--verify", commit + "^{commit}").decode("ascii").strip()
    spec = f"{oid}:./{name}"
    if anchor:
        old = entry(git("cat-file", "blob", spec), anchor)
        return hashlib.sha256(old).hexdigest() == digest
    return git("rev-parse", "--verify", spec) == git("hash-object", "--no-filters", "--", name)


def inspect_ref(root: Path, locator: str, revision: str, hashes: dict[str, str]) -> dict:
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", locator) and not re.match(r"^[A-Za-z]:", locator):
        return {"state": "unknown", "reason": "external-reference"}
    name, separator, anchor = locator.partition("#")
    path = root / name
    if (not name or "\\" in name or ":" in name or PurePosixPath(name).is_absolute()
            or ".." in PurePosixPath(name).parts or PurePosixPath(name).as_posix() != name
            or (separator and not anchor)):
        return {"state": "review", "reason": "invalid-path"}
    try:
        if not path.resolve().is_relative_to(root):
            return {"state": "review", "reason": "outside-project"}
        if not path.is_file():
            return {"state": "review", "reason": "missing-file"}
        if locator not in hashes:
            hashes[locator] = digest_file(path, anchor)
    except UnicodeError:
        return {"state": "review", "reason": "invalid-entry-encoding"}
    except ValueError as exc:
        return {"state": "review", "reason": str(exc)}
    except (OSError, RuntimeError):
        return {"state": "review", "reason": "unreadable-file"}
    digest = hashes[locator]
    details = {"current": "sha256:" + digest}
    if not revision:
        return dict(details, state="unknown", reason="no-revision")
    kind, _, value = revision.partition(":")
    if not value:
        return dict(details, state="review", reason="invalid-revision")
    if kind == "sha256":
        if not re.fullmatch("[a-fA-F0-9]{64}", value):
            return dict(details, state="review", reason="invalid-sha256")
        matches = digest == value.lower()
    elif kind == "git":
        try:
            matches = git_matches(root, name, anchor, value, digest)
        except (OSError, subprocess.SubprocessError, ValueError):
            return dict(details, state="unknown", reason="git-baseline-unavailable")
    else:
        return dict(details, state="unknown", reason="unsupported-revision")
    return dict(details, state="matched" if matches else "review",
                reason="same-content" if matches else "content-changed")

def check_project_state(project_docs_root: Path, *, include_example: bool = False) -> dict:
    docs = project_docs_root.resolve(strict=True)
    root = docs.parent
    if not docs.is_dir():
        raise ValueError("Expected a project-docs directory")
    packs = []
    for workflow in sorted(docs.iterdir()):
        if not include_example and workflow.name == "07-worked-example":
            continue
        folder = workflow / "task-packs"
        if not folder.is_dir():
            continue
        for path in sorted(folder.glob("*.md")):
            if not path.resolve().is_relative_to(root):
                raise ValueError(f"Task-pack outside project: {path.name}")
            packs.append(parse_pack(path.relative_to(root).as_posix(), path.read_text(encoding="utf-8-sig")))
    if not packs:
        raise ValueError("No task-packs in scope under <workflow>/task-packs/*.md "
                         "(use --include-example for 07-worked-example)")

    checks, findings = [], []
    hashes, cache = {}, {}
    consumers = defaultdict(set)
    outputs = defaultdict(set)
    queue = deque()
    for pack in packs:
        def flag(reason: str, scope: str = "", line: int = 0, ref: str = "") -> None:
            findings.append(dict(pack=pack.path, reason=reason, output=scope, line=line, ref=ref))
            queue.append((pack.path, scope))

        if "needs-review" in (pack.status, pack.validity):
            flag("manual-review")
        for error in pack.errors:
            flag(error)
        for record in pack.references:
            scope = record.applies_to or record.target
            if scope:
                outputs[pack.path].add(scope)
            if record.role == "evidence" and not record.target:
                checks.append(dict(pack=pack.path, line=record.line, role="target",
                                   ref="", revision="", state="unknown", reason="no-target"))
            if record.result in ("fail", "inconclusive"):
                flag("evidence-" + record.result, scope, record.line, record.ref)
            refs = [(record.role, record.ref, record.revision)]
            if record.target:
                refs.append(("target", record.target, record.target_revision))
            if record.applies_to and record.applies_to != record.target:
                refs.append(("output", record.applies_to, ""))
            for role, ref, revision in refs:
                if role in ("input", "evidence"):
                    consumers[ref].add((pack.path, scope))
                key = (ref, revision)
                if key not in cache:
                    cache[key] = inspect_ref(root, ref, revision, hashes)
                result = cache[key]
                if role == "output" and result["reason"] == "no-revision":
                    continue
                checks.append(dict(pack=pack.path, line=record.line, role=role,
                                   ref=ref, revision=revision, **result))
                if result["state"] == "review":
                    flag(role + ":" + result["reason"], scope, record.line, ref)

    # A specific output affects whole-pack consumers, but never its siblings.
    visited, affected = set(), set()
    while queue:
        pack_path, scope = queue.popleft()
        if (pack_path, scope) in visited:
            continue
        visited.add((pack_path, scope))
        affected.add(pack_path)
        sources = {pack_path} | ({scope} if scope else outputs[pack_path])
        for source in sorted(sources):
            for downstream in sorted(consumers[source]):
                if downstream not in visited:
                    queue.append(downstream)
                    findings.append(dict(pack=downstream[0], reason="upstream-review",
                                         output=downstream[1], line=0, ref=source))
    unknown = sum(c["state"] == "unknown" for c in checks)
    return {
        "schema_version": 1,
        "summary": {"packs": len(packs), "review": len(affected), "unknown_checks": unknown,
                    "untracked_packs": sum(not p.references for p in packs)},
        "packs": [asdict(p) for p in packs],
        "consumers": {
            ref: [dict(pack=name, output=output) for name, output in sorted(consumers[ref])]
            for ref in sorted(consumers)
        },
        "checks": checks,
        "review": sorted(affected),
        "findings": findings,
    }


def render_markdown(report: dict) -> str:
    s = report["summary"]
    lines = ["# Project review", "",
             f"{s['packs']} packs, {s['review']} need review, {s['unknown_checks']} unresolved version checks, "
             f"{s['untracked_packs']} packs without references.", "",
             "Scope: recorded references only. This report does not certify delivery."]
    for path in report["review"]:
        lines += ["", f"## {path}"]
        for item in report["findings"]:
            if item["pack"] == path:
                where = f" (line {item['line']})" if item["line"] else ""
                output = f" -> {item['output']}" if item["output"] else ""
                lines.append(f"- {item['reason']}{where} {item['ref']}{output}".rstrip())
    if s["unknown_checks"]:
        lines += ["", "## Unable to verify automatically"]
        for check in report["checks"]:
            if check["state"] == "unknown":
                lines.append(f"- {check['pack']}:{check['line']} {check['role']} "
                             f"{check['ref']} ({check['reason']})")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project_docs", type=Path)
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--include-example", action="store_true",
                        help="also scan the reserved 07-worked-example workflow")
    args = parser.parse_args()
    try:
        report = check_project_state(args.project_docs, include_example=args.include_example)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.format == "json"
          else render_markdown(report))
    return 1 if report["review"] else 0


if __name__ == "__main__":
    sys.exit(main())
