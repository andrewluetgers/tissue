# Development Readiness Check (2026-05-15)

This file records a local environment smoke-test for this repo.

## Confirmed working

- Node.js and pnpm are installed (`node v22.22.2`, `pnpm 11.1.2`).
- Python and uv are installed (`Python 3.12.13`, `uv 0.7.22`).
- JS dependencies are present (`pnpm install` reported up to date).
- Web app builds successfully (`pnpm --filter @tissue/web build`).
- Web app can be run headlessly and served over localhost (`pnpm preview` + `curl` against `http://127.0.0.1:4174`).

## Currently blocked in this environment

- Python dependency sync and Python package execution are blocked by network tunnel failures to `files.pythonhosted.org` during wheel download.
- As a result, `uv sync --all-packages` and `pnpm py:ds` fail until outbound package-download connectivity is fixed.
