# Prompt Templates

Use these templates as the user message content for `scripts/gemini-ui-review.mjs`.

## 1) Doctrine prompt

```text
Create a frontend design doctrine for this product.

Inputs:
- Product:
- Audience:
- Brand constraints:
- Accessibility constraints:
- Implementation time budget:
- Routes:

Output:
- Design principles (5-8)
- Design tokens (type, color, spacing, radius, elevation)
- Navigation model
- Content hierarchy model
- State model (idle, hover, active, loading, empty, error)
- Mobile adaptation rules
- P0/P1/P2 implementation order
```

## 2) Mockup pack prompt

```text
Generate high-fidelity review-only frontend mockups for the following routes:
- <route 1>
- <route 2>
- <route 3>

Constraints:
- Keep one consistent visual language
- Keep motion subtle
- Include responsive desktop/mobile behavior
- Include realistic placeholder content
- Include key interaction states

Output:
- Exactly one self-contained HTML file
- Return one fenced ```html block only
- No prose outside the code block
```

## 3) Harmonization prompt

```text
Harmonize these mockup files into one master mockup:
- <file A>
- <file B>

Requirements:
- Unify tokens, components, states, and nav behavior
- Resolve inconsistencies in spacing/radius/shadows
- Keep one accent palette
- Keep forum and chat patterns consistent
- Keep implementation practical

Output:
- One self-contained HTML file
- One fenced ```html block only
```

## 4) Implementation handoff prompt

```text
Based on the approved master mockup, produce an implementation handoff.

Output:
- Component map by route
- Shared primitives and tokens
- Data contract assumptions
- P0/P1/P2 execution plan
- Migration strategy from current UI
- Explicit risks and mitigations

Constraints:
- No backend wiring yet
- Prioritize visual parity and interaction hierarchy first
```
