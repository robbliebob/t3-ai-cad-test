# Interactive UX contract

## Phase 0: permission first
Ask for authorization **before any other question**. Offer A (authorized desktop/CAD), B (authorized browser/CAD only), C (no control). Access is NOT obtained by typing A or clicking a website button; the host/tool must independently grant access. Identify the actual connected tool and what it can do. Never imply this repo provides a desktop agent.

## Multiple-choice interview
Each question has A/B/C/D choices and `Other (type your answer)`. Prefer 4–7 questions, grouped by geometry, game piece, performance, materials, budget, CAD and constraints. Only ask relevant questions. Display examples such as `1B, 2D (other: 600 mm), 3A`. Never silently accept a default. Clarify contradictions and units.

## Stage gates
At the end of each stage show actual results, unresolved risks and `Continue? [A] Continue [B] Revise [C] Stop`. Wait. A genuine button requires host UI support; text-only fallback is mandatory. Separate approval required for download/import/write/delete. Do not claim native buttons exist when unavailable.

## Minimal progress display
`Access [x] | Questions [x] | Brief [ ] | Calculations [ ] | Sourcing [ ] | CAD [ ] | Validation [ ]`.
