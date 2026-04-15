from __future__ import annotations

import importlib.util
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any


SCRIPT_PATH = (
    Path(__file__).resolve().parents[1] / "scripts" / "validate_project_docs_scaffold.py"
)
SCAFFOLD_ROOT = (
    Path(__file__).resolve().parents[1] / "scaffold" / "project-docs"
)


def load_module() -> Any:
    spec = importlib.util.spec_from_file_location("validate_project_docs_scaffold", SCRIPT_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Unable to load validate_project_docs_scaffold module.")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class ValidateProjectDocsScaffoldTests(unittest.TestCase):
    def test_scaffold_includes_workflow_registry_template(self) -> None:
        registry_path = SCAFFOLD_ROOT / "00-system-overview" / "workflow-registry.md"
        self.assertTrue(registry_path.exists())

    def test_scaffold_root_readme_mentions_current_state_in_startup_path(self) -> None:
        readme_path = SCAFFOLD_ROOT / "README.md"
        text = readme_path.read_text(encoding="utf-8")
        self.assertIn("the workflow `current-state.md`", text)

    def test_worked_example_includes_example_handoff(self) -> None:
        handoff_path = SCAFFOLD_ROOT / "07-worked-example" / "example-handoff.md"
        self.assertTrue(handoff_path.exists())

    def test_flags_unrenamed_template_and_placeholder_content(self) -> None:
        module = load_module()
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            project_docs_root = tmp_path / "project-docs"
            shutil.copytree(SCAFFOLD_ROOT, project_docs_root)

            errors = module.validate_project_docs(project_docs_root)

            self.assertTrue(any("01-workflow-template" in error for error in errors))
            self.assertTrue(any("replace with" in error.lower() for error in errors))

    def test_passes_for_minimally_instantiated_project_docs(self) -> None:
        module = load_module()
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            project_docs_root = tmp_path / "project-docs"
            shutil.copytree(SCAFFOLD_ROOT, project_docs_root)

            template_dir = project_docs_root / "01-workflow-template"
            workflow_dir = project_docs_root / "01-example-workflow"
            template_dir.rename(workflow_dir)

            replacements = {
                project_docs_root / "README.md": "# Project Docs\n\n## Read This First\n\n1. `project-docs/00-system-overview/reading-paths.md`\n2. `project-docs/01-example-workflow/overview.md`\n3. `project-docs/01-example-workflow/how-to-start.md`\n4. `project-docs/01-example-workflow/current-state.md`\n",
                project_docs_root / "00-system-overview" / "workflow-registry.md": "# Workflow Registry\n\n## Formal Workflows\n\n### `01-example-workflow`\n\n- State: active\n- Reason: Example instantiated workflow\n- Current Role: Example operational workflow\n\n## Emerging Workflows\n\n- None.\n",
                workflow_dir / "overview.md": "# Workflow Overview\n\n## Workflow Name\n\n- Example workflow\n\n## Goal\n\n- Maintain one operational example workflow.\n",
                workflow_dir / "how-to-start.md": "# How To Start\n\n## Read First\n\n1. `project-docs/01-example-workflow/current-state.md`\n\n## Check First\n\n- Verify current status.\n",
                workflow_dir / "inputs-and-outputs.md": "# Inputs And Outputs\n\n## Inputs\n\n- Example input.\n\n## Outputs\n\n- Example output.\n",
                workflow_dir / "current-state.md": "# Current State\n\n## Metadata\n\n- Status: active\n- Last Updated: 2026-04-13\n- Owner: example-owner\n- Next Review: 2026-04-20\n\n## Active Task Packs\n\n- `example-task-pack`\n\n## Open Questions\n\n- None.\n",
                workflow_dir / "decision-log.md": "# Decision Log\n\n## Metadata\n\n- Status: active\n- Last Updated: 2026-04-13\n- Owner: example-owner\n\n## Decision Entries\n\n### DEC-001\n- Date: 2026-04-13\n- Status: accepted\n- Owner: example-owner\n- Summary: Keep one example workflow.\n- Rationale: Needed for scaffold validation.\n- Source: local example\n",
                workflow_dir / "root-causes.md": "# Root Causes\n\n## Metadata\n\n- Status: active\n- Last Updated: 2026-04-13\n- Owner: example-owner\n\n## Root Cause Entries\n\n### RC-001\n- Date: 2026-04-13\n- Status: confirmed\n- Owner: example-owner\n- Symptom: Placeholder remained.\n- Direct Cause: Template text was not replaced.\n- Root Cause: The scaffold was not instantiated.\n- Prevention: Run the validator.\n- Source: local example\n",
                workflow_dir / "task-packs" / "example-task-pack.md": "# Task Pack: Example Task Pack\n\n## Metadata\n\n- Status: active\n- Last Updated: 2026-04-13\n- Owner: example-owner\n- Scope: Example instantiated task-pack\n\n## Current Status\n\n- Ready for handoff.\n\n## Next Actions\n\n- None.\n",
            }
            for path, content in replacements.items():
                path.write_text(content, encoding="utf-8")

            errors = module.validate_project_docs(project_docs_root)
            self.assertEqual(errors, [])

    def test_flags_adopted_root_readme_without_current_state(self) -> None:
        module = load_module()
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            project_docs_root = tmp_path / "project-docs"
            shutil.copytree(SCAFFOLD_ROOT, project_docs_root)

            template_dir = project_docs_root / "01-workflow-template"
            workflow_dir = project_docs_root / "01-example-workflow"
            template_dir.rename(workflow_dir)

            replacements = {
                project_docs_root / "README.md": "# Project Docs\n\n## Read This First\n\n1. `project-docs/00-system-overview/reading-paths.md`\n2. `project-docs/01-example-workflow/overview.md`\n3. `project-docs/01-example-workflow/how-to-start.md`\n4. `project-docs/01-example-workflow/task-packs/example-task-pack.md`\n",
                project_docs_root / "00-system-overview" / "workflow-registry.md": "# Workflow Registry\n\n## Formal Workflows\n\n### `01-example-workflow`\n\n- State: active\n- Reason: Example instantiated workflow\n- Current Role: Example operational workflow\n\n## Emerging Workflows\n\n- None.\n",
                workflow_dir / "overview.md": "# Workflow Overview\n\n## Workflow Name\n\n- Example workflow\n\n## Goal\n\n- Maintain one operational example workflow.\n",
                workflow_dir / "how-to-start.md": "# How To Start\n\n## Read First\n\n1. `project-docs/01-example-workflow/current-state.md`\n\n## Check First\n\n- Verify current status.\n",
                workflow_dir / "inputs-and-outputs.md": "# Inputs And Outputs\n\n## Inputs\n\n- Example input.\n\n## Outputs\n\n- Example output.\n",
                workflow_dir / "current-state.md": "# Current State\n\n## Metadata\n\n- Status: active\n- Last Updated: 2026-04-13\n- Owner: example-owner\n- Next Review: 2026-04-20\n\n## Active Task Packs\n\n- `example-task-pack`\n\n## Open Questions\n\n- None.\n",
                workflow_dir / "decision-log.md": "# Decision Log\n\n## Metadata\n\n- Status: active\n- Last Updated: 2026-04-13\n- Owner: example-owner\n\n## Decision Entries\n\n### DEC-001\n- Date: 2026-04-13\n- Status: accepted\n- Owner: example-owner\n- Summary: Keep one example workflow.\n- Rationale: Needed for scaffold validation.\n- Source: local example\n",
                workflow_dir / "root-causes.md": "# Root Causes\n\n## Metadata\n\n- Status: active\n- Last Updated: 2026-04-13\n- Owner: example-owner\n\n## Root Cause Entries\n\n### RC-001\n- Date: 2026-04-13\n- Status: confirmed\n- Owner: example-owner\n- Symptom: Placeholder remained.\n- Direct Cause: Template text was not replaced.\n- Root Cause: The scaffold was not instantiated.\n- Prevention: Run the validator.\n- Source: local example\n",
                workflow_dir / "task-packs" / "example-task-pack.md": "# Task Pack: Example Task Pack\n\n## Metadata\n\n- Status: active\n- Last Updated: 2026-04-13\n- Owner: example-owner\n- Scope: Example instantiated task-pack\n\n## Current Status\n\n- Ready for handoff.\n\n## Next Actions\n\n- None.\n",
            }
            for path, content in replacements.items():
                path.write_text(content, encoding="utf-8")

            errors = module.validate_project_docs(project_docs_root)

            self.assertTrue(any("current-state.md" in error for error in errors))

    def test_flags_missing_maintenance_directories(self) -> None:
        module = load_module()
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            project_docs_root = tmp_path / "project-docs"
            shutil.copytree(SCAFFOLD_ROOT, project_docs_root)
            shutil.rmtree(project_docs_root / "06-handoffs-and-doc-maintenance" / "handoffs")

            errors = module.validate_project_docs(project_docs_root)

            self.assertTrue(any("handoffs" in error for error in errors))

    def test_flags_missing_workflow_registry(self) -> None:
        module = load_module()
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            project_docs_root = tmp_path / "project-docs"
            shutil.copytree(SCAFFOLD_ROOT, project_docs_root)
            registry_path = project_docs_root / "00-system-overview" / "workflow-registry.md"
            if registry_path.exists():
                registry_path.unlink()

            errors = module.validate_project_docs(project_docs_root)

            self.assertTrue(any("workflow-registry.md" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
