# Frontend Quality Gate Checklist

Use this checklist before asking to implement.

## System consistency

- Typography scale is consistent across all pages.
- Radius scale uses only defined steps.
- Elevation/shadow levels are consistent by component importance.
- Accent color usage is disciplined and not overused.
- Nav active and hover states are consistent across routes.

## Usability and hierarchy

- Each page has one obvious primary action.
- Secondary actions are visually subordinate.
- Scan order is clear on desktop and mobile.
- Empty states explain what to do next.
- Loading and error states are defined for key flows.

## Chat and citations

- Message bubble roles are visually distinct.
- Citation anchors are scannable and clickable.
- Citation panel/cards are readable with multiline formatting.
- Multiple citations do not collapse into unreadable inline noise.

## Forum scalability

- Thread list has pagination or load-more behavior.
- Composer footprint does not crowd long lists.
- Long titles and metadata do not overflow.
- Thread detail keeps reply hierarchy readable at scale.

## Accessibility

- Small text contrast meets WCAG AA.
- Keyboard focus states are visible and consistent.
- Interactive targets are adequately sized on mobile.
- Motion is subtle and reduced-motion safe.

## Implementation readiness

- Shared primitives are identified (button, card, input, nav, badge, table, chat).
- Route-level components are mapped.
- P0/P1/P2 plan is explicit.
- Open decisions requiring user approval are listed.
