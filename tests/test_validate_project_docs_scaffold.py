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

    def test_restart_route_reads_review_reminders_before_task_pack(self) -> None:
        paths = SCAFFOLD_ROOT / "00-system-overview" / "reading-paths.md"
        route = paths.read_text(encoding="utf-8").split("### If you need to resume task-pack")[1]
        self.assertLess(route.index("current-state.md"), route.index("task-packs/"))

    def test_task_pack_reference_format(self) -> None:
        template = SCAFFOLD_ROOT / "01-workflow-template" / "task-packs" / "example-task-pack.md"
        example = SCAFFOLD_ROOT / "07-worked-example" / "task-packs" / "example-bugfix-cluster.md"
        for path in (template, example):
            with self.subTest(path=path):
                text = path.read_text(encoding="utf-8")
                self.assertIn("## Depends On\n\n- Ref: ", text)
                self.assertIn("## Verified By\n\n- Ref: ", text)
                self.assertIn("\n  Method: ", text)
                self.assertIn("\n  Result: ", text)
        template_text = template.read_text(encoding="utf-8")
        self.assertIn("## Acceptance Criteria\n", template_text)
        verification = template_text.split("## Verified By")[1].split("\n## ")[0]
        for field in ("Revision", "Target", "Target Revision"):
            self.assertIn(f"\n  {field}: ", verification)

    def test_worked_example_links_pending_review_and_uses_resolvable_refs(self) -> None:
        workflow = SCAFFOLD_ROOT / "07-worked-example"
        pack = workflow / "task-packs" / "example-bugfix-cluster.md"
        text = pack.read_text(encoding="utf-8")
        self.assertIn("- Status: completed\n", text)
        self.assertIn("- Validity: needs-review\n", text)
        self.assertIn("  Target: project-docs/README.md\n", text)
        self.assertIn("\n  Result: pass\n", text)
        state = (workflow / "current-state.md").read_text(encoding="utf-8")
        actions = state.split("## Next Actions")[1].split("\n## ")[0]
        self.assertIn(f"](task-packs/{pack.name})", actions)
        for line in text.splitlines():
            if line.startswith("- Ref: "):
                path, _, entry = line.removeprefix("- Ref: ").partition("#")
                target = SCAFFOLD_ROOT.parent / path
                self.assertTrue(target.is_file(), path)
                if entry:
                    self.assertIn(f"### {entry}", target.read_text(encoding="utf-8").splitlines())

    def test_review_instructions_precede_default_reading_route(self) -> None:
        entry = (SCAFFOLD_ROOT / "README.md").read_text(encoding="utf-8")
        before_route = entry.split("1. `project-docs/00-system-overview/reading-paths.md`")[0]
        self.assertIn("Record expectations before opening the candidate", before_route)

    def test_comparison_fields_match_standard(self) -> None:
        state = SCAFFOLD_ROOT / "01-workflow-template" / "current-state.md"
        facts = state.read_text(encoding="utf-8").split("## Stable Facts")[1].split("\n## ")[0]
        standard = SCRIPT_PATH.parents[1] / "standards" / "project-docs-standard.md"
        rules = standard.read_text(encoding="utf-8")
        for field in ("Accepted Baseline", "Current Candidate", "Selection Criterion"):
            self.assertIn(field, facts)
            self.assertIn(f"- {field}: ", rules)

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
