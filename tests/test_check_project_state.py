from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
from check_project_state import check_project_state, render_markdown


def pinned(data: str) -> str:
    return "sha256:" + hashlib.sha256(data.encode()).hexdigest()


def inputs(ref: str, revision: str = "") -> str:
    suffix = f"  Revision: {revision}\n" if revision else ""
    return f"## Depends On\n\n- Ref: {ref}\n{suffix}"


def proof(target: str, result: str = "pass") -> str:
    return (f"## Verified By\n\n- Ref: {target}.log\n  Revision: {pinned('checked')}\n"
            f"  Target: {target}\n  Target Revision: {pinned('v1')}\n"
            f"  Method: Compare values\n  Result: {result}\n")


class StateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.docs = self.root / "project-docs"

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data.encode())

    def pack(self, name, data, workflow="01-main"):
        path = f"project-docs/{workflow}/task-packs/{name}.md"
        self.write(path, data)
        return path

    def check(self):
        return check_project_state(self.docs)

    def cli(self, *args):
        return subprocess.run([sys.executable, "-X", "utf8", "-B", str(SCRIPTS / "check_project_state.py"),
                               str(self.docs), *args], capture_output=True, encoding="utf-8")

    def test_legacy_and_ignored_examples(self):
        self.pack("old", "## Metadata\n- Status: completed\n## Next Actions\n- None.\n"
                  "~~~markdown\n## Depends On\n- Ref: absent\n~~~\n<!--\n## Depends On\n- Ref: gone\n-->")
        report = self.check()
        self.assertEqual(report["review"], [])
        self.assertEqual(report["summary"]["untracked_packs"], 1)

    def test_manual_review_preserves_progress_and_handles_cycles(self):
        a = self.pack("a", "## Metadata\n- Status: completed\n- Validity: needs-review\n"
                      + inputs("project-docs/01-main/task-packs/b.md"))
        b = self.pack("b", inputs(a))
        c = self.pack("c", "## Metadata\n- Status: needs-review\n")
        report = self.check()
        self.assertEqual(report["review"], [a, b, c])
        self.assertEqual(report["packs"][0]["status"], "completed")

    def test_evidence_withdrawal_propagates_only_to_consumers(self):
        for name in ("a", "b"):
            self.write(name, "v1")
            self.write(name + ".log", "checked")
        producer = self.pack("produce", proof("a") + proof("b").split("\n\n", 1)[1])
        table = self.pack("table", inputs("a"), "02-report")
        self.pack("independent", inputs("b"))
        summary = self.pack("summary", inputs(table))
        whole = self.pack("whole", inputs(producer))
        self.assertEqual(self.check()["review"], [])
        (self.root / "a.log").unlink()
        report = self.check()
        self.assertEqual(set(report["review"]), {producer, table, summary, whole})
        self.assertIn("evidence:missing-file", render_markdown(report))
        self.write("a.log", "checked")
        self.assertEqual(self.check()["review"], [])

    def test_per_output_input_and_shared_input(self):
        for name in ("a", "b", "shared"):
            self.write(name, "v1")
        p = self.pack("produce", inputs("missing") + "  For: a\n- Ref: shared\n"
                      "  For: b\n- Ref: shared\n  Revision: " + pinned("v1"))
        a = self.pack("left", inputs("a"))
        b = self.pack("right", inputs("b"))
        self.assertEqual(set(self.check()["review"]), {p, a})
        self.write("shared", "v2")
        self.assertEqual(set(self.check()["review"]), {p, a, b})

    def test_evidence_and_target_revisions_are_independent(self):
        self.write("report", "v2")
        self.write("report.log", "checked")
        self.pack("check", proof("report"))
        self.assertIn("target:content-changed", render_markdown(self.check()))
        self.write("report", "v1")
        self.write("report.log", "withdrawn")
        self.assertIn("evidence:content-changed", render_markdown(self.check()))
        self.write("report.log", "checked")
        for result in ("fail", "inconclusive"):
            self.pack("check", proof("report", result))
            self.assertIn("evidence-" + result, render_markdown(self.check()))

    def test_invalid_records_and_paths(self):
        for index, body in enumerate([
            inputs("../outside"), inputs("/absolute"), inputs("data", "sha256:bad"),
            "## Verified By\n- Ref: data\n  Result: pass\n",
            "## Depends On\n- Ref: data\n  Revision: run:1\n  Revision: run:2",
            "## Verified By\n- Ref: data\n  Target Revision: git:abcd\n  Method: verify\n  Result: pass",
        ]):
            self.pack(str(index), body)
        self.write("data", "x")
        self.assertEqual(len(self.check()["review"]), 6)

    def test_unknowns_distinct_from_review(self):
        self.write("input", "v")
        self.pack("unknown", inputs("input", "run:042") + "- Ref: input\n"
                  "- Ref: https://example.invalid/report\n- Ref: input\n  Revision: git:deadbee\n")
        report = self.check()
        self.assertEqual(report["review"], [])
        self.assertEqual(report["summary"]["unknown_checks"], 4)
        self.assertEqual(report["checks"][0]["current"], pinned("v"))

    def test_missing_and_duplicate_anchors(self):
        self.pack("decision", inputs("log.md#DEC-1"))
        self.write("log.md", "### DEC-10\n")
        self.assertIn("missing-entry", render_markdown(self.check()))
        self.write("log.md", "### DEC-1\n### DEC-1\n")
        self.assertIn("ambiguous-entry", render_markdown(self.check()))

    def test_pinned_evidence_without_target_is_explicitly_unresolved(self):
        self.write("proof", "checked")
        pack = self.pack("legacy", "## Verified By\n- Ref: proof\n  Revision: "
                         + pinned("checked") + "\n  Method: Compare\n  Result: pass")
        report = self.check()
        self.assertEqual(report["summary"]["unknown_checks"], 1)
        self.assertIn("no-target", render_markdown(report))
        self.assertEqual(report["consumers"]["proof"], [{"pack": pack, "output": ""}])

    def test_evidence_pack_propagates_through_scoped_output(self):
        review = self.pack("review", inputs("absent"))
        self.write("a", "v1")
        owner = self.pack("owner", proof("a").replace("a.log", review))
        dependent = self.pack("dependent", inputs("a"), "02-other")
        report = self.check()
        self.assertEqual(set(report["review"]), {review, owner, dependent})
        self.assertEqual(report["consumers"][review], [{"pack": owner, "output": "a"}])

    @unittest.skipUnless(shutil.which("git"), "requires Git")
    def test_git_working_tree_and_section_comparison(self):
        def git(*args):
            return subprocess.check_output(["git", "-c", "core.autocrlf=false", "-c", "commit.gpgSign=false",
                                            "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                                            "-c", "core.hooksPath=disabled-hooks", *args], cwd=self.root).strip()
        git("init", "-q")
        self.write("log file.md", "### DEC-1\nA\n### DEC-2\nB\n")
        git("add", "log file.md")
        git("commit", "-qm", "base")
        rev = "git:" + git("rev-parse", "--short", "HEAD").decode()
        full = self.pack("full", inputs("log file.md", rev))
        part = self.pack("entry", inputs("log file.md#DEC-1", rev))
        self.assertEqual([c["state"] for c in self.check()["checks"]], ["matched", "matched"])
        self.write("log file.md", "### DEC-1\nA\n### DEC-2\nC\n")
        self.assertEqual(self.check()["review"], [full])
        self.write("log file.md", "### DEC-1\nD\n### DEC-2\nC\n")
        self.assertEqual(self.check()["review"], [part, full])

    def test_cli_json_exit_codes_and_read_only(self):
        self.assertEqual(self.cli().returncode, 2)
        self.pack("example", "## Acceptance Criteria\n- Compare both groups\n" + inputs("表.csv", pinned("ok")))
        self.assertEqual(self.cli().returncode, 1)
        self.write("表.csv", "ok")
        def snapshot():
            return {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        before = snapshot()
        result = self.cli("--format", "json")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["schema_version"], 1)
        self.assertEqual(report["packs"][0]["criteria"], ["Compare both groups"])
        self.assertEqual(report, self.check())
        self.assertEqual(before, snapshot())

    def test_scaffold_example_is_opt_in(self):
        self.pack("real", "## Metadata\n- Status: active\n")
        demo = self.pack("demo", "## Metadata\n- Validity: needs-review\n", "07-worked-example")
        self.assertEqual(self.check()["review"], [])
        result = self.cli("--include-example", "--format", "json")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)["review"], [demo])


if __name__ == "__main__":
    unittest.main()
