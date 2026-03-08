# Gemini Studio

`gemini-studio` is a public-facing monorepo for Gemini-oriented skills and reusable software.

It is organized around one simple split:
- `skills/` holds the reusable runbooks
- `packages/` holds the reusable tooling

## Initial package map

- `packages/ui-workbench` — UI review, pack checking, and authenticated screenshot tooling
- `packages/infocard-gen` — visual-brief-to-image tooling and spec templates
- `packages/podcast-lab` — structured podcast/dialogue generation tooling

## Initial skill map

- `skills/gemini-frontend-studio` — frontend design and critique workflow
- `skills/gemini-infographic-genai` — image-generation workflow
- `skills/gemini-podcast-studio` — podcast/dialogue workflow

## Monorepo standard

See `docs/monorepo-standard.md` for the package boundary and absorption rule.
