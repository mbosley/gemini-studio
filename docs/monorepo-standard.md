# Gemini Studio Monorepo Standard

## Purpose

`gemini-studio` is the default public-facing monorepo for Mitchell's Gemini-oriented tools and reusable skills.

Use it when a Gemini-facing workflow has both:
- a reusable skill or runbook layer
- a reusable software layer

The goal is one coherent place for:
- Gemini-facing skills
- reusable tooling packages
- synthetic examples
- shared docs and publishing boundaries

## Default rule

New Gemini-oriented tooling should default to the monorepo unless there is a strong reason to keep it standalone.

That means:
- no new standalone repo for each small Gemini utility
- standalone repos can be incubators, but stable utilities should be absorbed
- `gemini-ui-workbench` is the first package to be absorbed under this rule

## Layout

```text
gemini-studio/
  skills/
    gemini-frontend-studio/
    gemini-infographic-genai/
    gemini-podcast-studio/
  packages/
    ui-workbench/
    infocard-gen/
    podcast-lab/
  examples/
  docs/
  policy/
```

## Boundary rules

Public monorepo content may include:
- generic prompts, specs, validators, CLIs, and synthetic examples
- package-level docs and tests
- reusable image/audio generation helpers
- reusable UI review and capture tooling

Public monorepo content must not include:
- private screenshots
- private Gemini session dumps
- client names or client-specific workflows
- private audio or meeting artifacts
- internal endpoints, keys, or configuration

## Package policy

### `packages/ui-workbench`
Absorbs the current `gemini-ui-workbench` functionality:
- session inspection
- implementation-pack gating
- authenticated screenshot capture
- synthetic fixture app and tests

### `packages/infocard-gen`
Hosts reusable visual-brief-to-image tooling:
- image generation scripts
- spec templates
- synthetic visual examples
- generation notes and QA guidance

### `packages/podcast-lab`
Hosts reusable podcast or dialogue-generation tooling harvested clean-room from meeting/podcast experiments:
- structured episode script format
- generation runners
- batch packaging helpers
- synthetic dialogue examples only

## Skills policy

The monorepo should also carry the public-facing Gemini skills as first-class artifacts under `skills/`.

Skills remain procedural and light. Tooling stays in `packages/`.

## Absorption rule

When a standalone Gemini repo becomes stable and clearly belongs to this family:
1. absorb it into `gemini-studio/packages/<name>/`
2. preserve its history locally until migration is settled
3. treat the standalone repo as legacy or redirectable, not as the long-term canonical home

## Current decision

As of 2026-03-07:
- adopt `gemini-studio` as the default Gemini monorepo
- absorb `gemini-ui-workbench` as `packages/ui-workbench`
- scaffold `infocard-gen` and `podcast-lab` as the next two package tracks
