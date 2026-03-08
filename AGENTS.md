# AGENTS.md

## Scope

This repo is the public-facing monorepo for Gemini-oriented skills and reusable tooling.

## Working rules

- Keep packages modular; do not mix project-specific assets into shared tooling.
- Keep `skills/` procedural and lightweight; executable code belongs in `packages/`.
- Prefer synthetic examples under `examples/` and package-local smoke tests.
- Treat standalone Gemini repos as incubation spaces; stable utilities should be absorbed here.
- Keep `README.md` and `LOG.md` current when the package map changes.

## Validation

- Run the narrowest relevant checks for the package you changed.
- For `packages/ui-workbench`, run the existing Node tests and smoke commands before closing a coherent slice.

## Boundaries

Do not copy private screenshots, private Gemini sessions, client artifacts, private audio, or product-specific governance docs into this repo.
