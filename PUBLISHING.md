# Publishing

## Goal

This file explains how to publish `project-docs-standard` as a standalone GitHub repository.

## Repository Readiness Checklist

- `README.md` explains the package clearly
- `scaffold/project-docs/` is complete
- validator tests pass
- no cache directories or generated artifacts are tracked
- worked example is internally consistent

## Local Validation

Run:

```bash
python tests/test_validate_project_docs_scaffold.py
```

Optional quick check:

```bash
python scripts/validate_project_docs_scaffold.py scaffold/project-docs
```

Expected result:

- the raw scaffold fails until instantiated

## Initialize Git Locally

From the repository root:

```bash
git init -b main
git add .
git commit -m "chore: initialize project-docs-standard repository"
```

## Publish To GitHub

After creating an empty GitHub repository:

```bash
git remote add origin <your-repository-url>
git push -u origin main
```

## License

This repository now includes the MIT License.
