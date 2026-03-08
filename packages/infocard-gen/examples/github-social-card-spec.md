# Social preview spec

## 1) Project context
- Project: Example tool repo
- Document or chapter: GitHub social preview card
- Stakeholder context: public GitHub visitors
- What this visual must help decide: whether the repo is a real reusable tool

## 2) Audience and use setting
- Primary audience: technical GitHub users
- Secondary audience: collaborators
- Display mode, screen, print, slide: GitHub social preview card
- Time available to read: under 5 seconds

## 3) Core message hierarchy
- Primary message: this repo helps review designs, check code, and capture results
- Secondary message: the workflow has three stages
- Tertiary message: the repo feels modern, simple, and technical

## 4) Must-include evidence
1.
- value or claim: Example Tool Repo
- unit and time reference: current repo title
- source tag: repo-name
- confidence level: high

2.
- value or claim: Review ideas • check changes • capture results
- unit and time reference: current summary
- source tag: summary
- confidence level: high

## 5) Must-not-lose constraints
- Non-negotiable terms: Example Tool Repo; Review; Check; Capture
- Terms to avoid: enterprise, platform, analytics, jargon
- Sensitive wording constraints: no client references

## 6) Visual architecture
- Preferred structure, flow, matrix, timeline, pyramid: left title area, right three-step blocks
- Dominant focal element: repo title
- Supporting blocks: one subtitle and three simple stage blocks
- Relative emphasis order: title, subtitle, stages

## 7) Text policy
- Text density, strict, balanced, rich: strict
- Max visible words target: 18
- Max words per label target: 5
- Language: English

## 8) Style and accessibility
- Desired tone: clean, dark, modern, restrained
- Color constraints: dark neutral background, one accent color
- Accessibility constraints, contrast, colorblind-safe: large text, high contrast

## 9) Footer and source line
- Exact footer source text: github.com/example/tool
- Caveat text, if required: none

## 10) Generation constraints
- Model: gemini-3-pro-image-preview
- Image size: 2K
- Master anchor image path: none
- Master anchor lock, fixed across reruns, yes or no: no
- Bootstrap mode, no anchor yet, yes or no: yes
- First-pass only, yes or no: yes
- Revision budget, max runs: 2
- No-edit-chain rule enabled, yes or no: yes

## 11) Revision focus, only if needed
- What is wrong in current image: n/a
- What must stay unchanged: plain-language framing and simple three-stage structure
- What to change precisely: n/a
- Confirm rerun uses the same master anchor and not a generated draft: yes
