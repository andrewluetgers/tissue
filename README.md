# tissue

Polyglot monorepo: Turborepo + pnpm (Node/React/TypeScript) alongside uv (Python).

## Toolchain

| Tool   | Version |
|--------|---------|
| Node   | 22.x (pinned via `.nvmrc` / `engines`) |
| pnpm   | 11.x (via Corepack, `packageManager` field) |
| Python | 3.12.x (pinned via `.python-version`) |
| uv     | latest |
| Turbo  | 2.9.x |

## Layout

```
apps/
  web/                  # React 19 + Vite 8 + Tailwind v4 + shadcn/ui
  notebook-example/     # JupyterLab workspace, imports the workspace DS package
packages/
  data-science-example/ # numpy / pandas / scikit-learn library
```

`pnpm-workspace.yaml` governs the JS workspaces; `[tool.uv.workspace]` in the
root `pyproject.toml` governs the Python workspace.

## First-time setup

```bash
# Enable pnpm 11 via Corepack
corepack enable
corepack prepare pnpm@11.1.2 --activate

# Install JS deps
pnpm install

# Install Python deps (creates .venv at repo root, links workspace packages)
uv sync --all-packages
```

## Common commands

```bash
pnpm dev                # run all dev tasks via Turbo
pnpm --filter @tissue/web dev   # Vite dev server

pnpm py:notebook        # launch JupyterLab on the notebook-example project
pnpm py:ds              # run the data-science-example CLI
uv run --package data-science-example pytest packages/data-science-example
```

## Adding shadcn/ui components

```bash
cd apps/web
pnpm dlx shadcn@latest add card dialog input
```

The project is pre-configured with `components.json`, Tailwind v4 CSS-first
theming in `src/index.css`, and the `Button` component as a starting point.
