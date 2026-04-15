from __future__ import annotations

import argparse
from pathlib import Path


REQUIRED_ROOT_DIRS = {
    "00-system-overview",
    "06-handoffs-and-doc-maintenance",
}
REQUIRED_ROOT_FILES = {
    "README.md",
}
REQUIRED_SYSTEM_OVERVIEW_FILES = {
    "overview.md",
    "repo-map.md",
    "reading-paths.md",
    "workflow-registry.md",
}
REQUIRED_WORKFLOW_FILES = {
    "overview.md",
    "how-to-start.md",
    "inputs-and-outputs.md",
    "current-state.md",
    "decision-log.md",
    "root-causes.md",
}
REQUIRED_MAINTENANCE_DIRS = {
    "handoffs",
    "compact-reports",
    "archive/handoffs",
}
PLACEHOLDER_TOKENS = (
    "replace with",
    "replace-with-",
    "yyyy-mm-dd",
)
PLACEHOLDER_EXEMPT_FILES = {
    "handoff-template.md",
    "compact-report-template.md",
    "archive-index.md",
}
METADATA_REQUIRED_TOKENS = (
    "- Status:",
    "- Last Updated:",
    "- Owner:",
)


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _is_workflow_dir(path: Path) -> bool:
    if not path.is_dir():
        return False
    if path.name in {"00-system-overview", "06-handoffs-and-doc-maintenance"}:
        return False
    return path.name[:2].isdigit()


def validate_project_docs(project_docs_root: Path) -> list[str]:
    root = Path(project_docs_root)
    errors: list[str] = []

    if not root.exists():
        return [f"Missing project-docs root: {root}"]

    for name in REQUIRED_ROOT_DIRS:
        if not (root / name).is_dir():
            errors.append(f"Missing required root directory: {name}")

    for name in REQUIRED_ROOT_FILES:
        if not (root / name).is_file():
            errors.append(f"Missing required root file: {name}")

    readme_path = root / "README.md"
    if readme_path.exists():
        readme_text = _read_text(readme_path)
        if "current-state.md" not in readme_text:
            errors.append("Root README default reading path should include workflow `current-state.md`.")

    system_overview_root = root / "00-system-overview"
    if system_overview_root.exists():
        for filename in REQUIRED_SYSTEM_OVERVIEW_FILES:
            if not (system_overview_root / filename).is_file():
                errors.append(f"Missing required system-overview file: 00-system-overview/{filename}")

    template_dir = root / "01-workflow-template"
    if template_dir.exists():
        errors.append("Template workflow directory still present: 01-workflow-template")

    maintenance_root = root / "06-handoffs-and-doc-maintenance"
    for rel_path in REQUIRED_MAINTENANCE_DIRS:
        if not (maintenance_root / rel_path).exists():
            errors.append(f"Missing maintenance directory: 06-handoffs-and-doc-maintenance/{rel_path}")

    workflow_dirs = [path for path in root.iterdir() if _is_workflow_dir(path)]
    for workflow_dir in workflow_dirs:
        for filename in REQUIRED_WORKFLOW_FILES:
            if not (workflow_dir / filename).is_file():
                errors.append(f"Missing required workflow file: {workflow_dir.name}/{filename}")

        current_state = workflow_dir / "current-state.md"
        if current_state.exists():
            current_state_text = _read_text(current_state)
            for token in METADATA_REQUIRED_TOKENS:
                if token not in current_state_text:
                    errors.append(f"Missing metadata token `{token}` in {workflow_dir.name}/current-state.md")

        task_packs_dir = workflow_dir / "task-packs"
        if task_packs_dir.exists():
            for task_pack in task_packs_dir.glob("*.md"):
                task_pack_text = _read_text(task_pack)
                if "## Next Actions" not in task_pack_text:
                    errors.append(f"Missing `## Next Actions` in {workflow_dir.name}/task-packs/{task_pack.name}")

    for path in root.rglob("*.md"):
        if path.name in PLACEHOLDER_EXEMPT_FILES:
            continue
        text = _read_text(path).lower()
        for token in PLACEHOLDER_TOKENS:
            if token in text:
                errors.append(f"Placeholder token `{token}` still present in {path.relative_to(root).as_posix()}")

    return sorted(set(errors))


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate an adopted project-docs tree.")
    parser.add_argument("project_docs_root", type=Path)
    args = parser.parse_args()

    errors = validate_project_docs(args.project_docs_root)
    if errors:
        for error in errors:
            print(error)
        raise SystemExit(1)
    print("project-docs validation passed")


if __name__ == "__main__":
    main()
