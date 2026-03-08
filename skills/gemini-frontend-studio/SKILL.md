---
name: gemini-frontend-studio
description: Use Gemini to design, critique, and harmonize frontend experiences, then hand off work into the `ui-workbench` package for inspection, gating, and screenshot verification.
---

# Gemini Frontend Studio

Use this skill for Gemini-first frontend design work.

Operating split:
- Gemini does the visual/design pass.
- `packages/ui-workbench` does session inspection, implementation-pack checking, and screenshot capture.
- Final acceptance depends on screenshot review, not chat-only output.

## Workflow

1. Define scope clearly.
2. Produce artifacts, not chat-only output.
3. Use ASCII layouts before major redesigns.
4. Evaluate every pass against an explicit UI rubric.
5. Gate implementation through `packages/ui-workbench` before writing files.
6. Verify with screenshots after implementation.

## Related package

- `packages/ui-workbench`

## References

- `references/prompt-templates.md`
- `references/checklist.md`
