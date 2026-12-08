# Repository Guidelines

## Project Structure & Module Organization

This repository is currently an empty scaffold; no source code, datasets, notebooks, or tests are present. Keep future analysis code in a clearly named directory such as `src/` or `notebooks/`, tests in `tests/`, and project documentation at the repository root. Store only appropriately licensed, non-sensitive data in a dedicated `data/` directory. Document the source and any preprocessing for each dataset.

## Build, Test, and Development Commands

No build system, dependency manifest, or test runner is configured yet, so there are no project commands to run. When adding a workflow, provide reproducible setup and execution instructions in the README. For Python analysis, a typical starting point is `python -m venv .venv`, followed by installing pinned dependencies and running scripts with `python -m ...`; document the exact commands once chosen.

## Coding Style & Naming Conventions

Use four spaces for Python indentation and follow PEP 8. Choose descriptive `snake_case` names for modules, functions, and variables; use `PascalCase` for classes. Keep notebooks focused, with a short purpose statement and ordered, restartable analysis steps. Avoid machine-specific paths and keep configuration such as file locations outside analysis logic. Adopt a formatter or linter only when the project establishes one, and record its invocation in the README.

## Testing Guidelines

There is no test framework or coverage target in the current scaffold. Add tests under `tests/`, name files `test_*.py`, and test data transformations and calculations with small, deterministic fixtures. Include the command to run the suite in the README when a test runner is selected.

## Commit & Pull Request Guidelines

Git history is unavailable in this checkout, so no existing commit convention can be confirmed. Use short, imperative commit subjects (for example, `Add emissions data validation`). Pull requests should explain the analysis or change, identify data sources and assumptions, include reproduction steps, and show relevant output or screenshots for visual changes. Do not commit secrets, credentials, or unlicensed data.
