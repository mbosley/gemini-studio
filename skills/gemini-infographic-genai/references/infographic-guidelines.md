# Infographic guidelines

Use this guide when preparing the spec text for `generate_infographic_image.py`.

## Core design rule

Infographic quality improves when content is selective and hierarchy is explicit.

Default to minimal text. More text increases corruption and reduces visual clarity.

If no anchor exists, do a bootstrap one-shot generation first.
Once one style is accepted, lock it as the master anchor image for that concept.
Do not feed generated drafts back as edit inputs.

## Spec structure

1. Decision message
- One sentence on what decision the visual supports.

2. Audience and context
- Who will read it and in what setting.
- Why this visual exists in the broader report or presentation.

3. Must-include facts
- 3 to 7 high-priority facts or claims.
- Prefer numbers with units and time references.
- Mark priority order.

4. Text budget guidance
- Set preferred text density: strict, balanced, or rich.
- Flag any phrases that must appear verbatim.
- Flag terms that must not appear.

5. Visual logic
- Preferred structure, for example flow, matrix, timeline, map-like layout.
- Dominant focal point and secondary elements.

6. Caveat and uncertainty
- One short caveat if evidence is mixed.

7. Source policy
- Exact source label footer text.

## Writing constraints

- Keep bullets short and concrete.
- Avoid jargon and policy abstractions.
- Avoid speculative claims.
- If confidence is low, say so plainly.

## Composition defaults

- Top: title and subtitle
- Center: one dominant story block
- Side blocks: only supporting metrics or context
- Bottom: caveat and source footer

## Text density policy

- `strict`: minimal labels, no long paragraphs, target under 45 visible words.
- `balanced`: short labels plus one short supporting sentence per block.
- `rich`: only when requested and only if legibility is preserved.

## Refinement policy

- Prefer one-shot generation from a strong spec.
- If no anchor exists, do one bootstrap generation to establish the master anchor.
- After lock-in, if output is wrong, revise the written spec and rerun from the same master anchor.
- Do not run edit chains using generated outputs as inputs.
- If entropy appears, tighten spec constraints and regenerate from the master anchor.

## QA checklist

- Main claim is visible in under 5 seconds.
- Numeric labels are readable at 100 percent zoom.
- Color contrast is high enough for projector use.
- No claim exceeds what the spec supports.
- No corrupted text or clipped labels.
