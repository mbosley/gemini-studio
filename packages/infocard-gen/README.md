# Infocard Gen

`infocard-gen` is the visual-brief-to-image package inside `gemini-studio`.

It holds the reusable software half of the infographic workflow:
- spec-driven image generation
- text-density controls
- run logging
- synthetic examples

## Current entrypoint

```bash
uv run scripts/generate_infographic_image.py \
  --spec-file examples/github-social-card-spec.md \
  --output-png tmp/example.png \
  --text-density strict \
  --image-size 2K
```

## Scope

In scope:
- generic image-generation tooling
- reusable spec templates
- synthetic examples

Out of scope:
- client visuals
- private stakeholder graphics
- project-specific prompt packets
