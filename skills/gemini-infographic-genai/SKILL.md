---
name: gemini-infographic-genai
description: Generate polished infographic images from a structured visual brief, using the `infocard-gen` package as the software layer.
---

# Gemini Infographic GenAI

Use this skill when the task is to turn a detailed brief into a polished static visual.

## Workflow

1. Write a full visual spec.
2. Start with one bootstrap generation.
3. If a style is accepted, keep one stable anchor.
4. Regenerate from the spec rather than editing generated drafts.
5. Keep visible text minimal and decision-focused.

## Related package

- `packages/infocard-gen`

## Canonical command

```bash
cd packages/infocard-gen
uv run scripts/generate_infographic_image.py \
  --spec-file examples/github-social-card-spec.md \
  --output-png tmp/out.png \
  --text-density strict \
  --image-size 2K
```

## References

- `references/spec-template.md`
- `references/infographic-guidelines.md`
