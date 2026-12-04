---
name: software-craft-glossary
description: Named software-craft concepts for building and reviewing better software — UX perception, interaction feel, input forgiveness, layout and visual stability, copy clarity, resilience, concurrency, consistency, performance, measurement, product judgment, and product evolution. Use when a problem needs the right vocabulary, when reviewing UX or architecture tradeoffs, or when a named concept can sharpen design and implementation decisions.
argument-hint: "[problem, surface, or term]"
triggers:
  - user
  - model
---

# Software Craft Glossary

Use this skill as a vocabulary-driven design and review lens. The goal is not to sprinkle jargon into answers. The goal is to find the precise named concept that makes a tradeoff visible, then apply it plainly.

## Operating rules

1. **Start from the user's problem, not from the glossary.** Identify the surface, failure, feeling, invariant, or measurement concern.
2. **Load only the relevant section file.** Do not read the whole glossary for a narrow question.
3. **Use at most 1–3 concepts in a reply unless the user asks for a broad audit.** Precision beats volume.
4. **Define terms in plain language when you use them.** Never assume the user knows the jargon.
5. **Separate adjacent concepts.** Example: perceived latency is not actual latency; safety is not liveness; graceful degradation is not optimistic UI.
6. **Convert concepts into decisions.** For each concept, use its diagnostic questions, design moves, and verification notes rather than stopping at the definition.
7. **Do not invent meanings.** If a term is missing or uncertain, say so and add it only after checking a reliable source.
8. **When implementation or review is requested, hand off to the specialist skill when available**: `apple-design` for fluid motion, `better-layout`/`better-interface` for interface review, `impeccable optimize` for CLS/performance, `design-taste-frontend` for measured frontend gates, and project-specific design rules when present.

## Route to the right section

| If the problem is about… | Read |
|---|---|
| Perceived speed, attention, cognitive effort, mental models, affordances | `terms/ux/perception-and-cognition.md` |
| Motion feel, physical interaction, animation timing, touch/drag behavior | `terms/ux/interaction-and-motion.md` |
| Human timing mistakes, forgiving inputs, undo, validation, destructive actions | `terms/ux/input-forgiveness-and-errors.md` |
| Labels, navigation, findability, disclosure, hierarchy | `terms/ux/navigation-and-information-architecture.md` |
| Loading, server round-trips, optimistic updates, stale data, rollback | `terms/ux/async-states-and-feedback.md` |
| Content jumping, CLS, reserved space, font/hydration shifts | `terms/ux/layout-stability.md` |
| Visual hierarchy, design tokens, alignment, radii, numerals, information density | `terms/ux/visual-consistency-and-density.md` |
| Microcopy, action labels, content ordering, concise interface language | `terms/ux/copy-and-content-clarity.md` |
| Keyboard, screen readers, motion sensitivity, contrast, zoom, inclusive interaction | `terms/ux/accessibility-and-inclusion.md` |
| Partial failure, retries, degradation, flow control, overload | `terms/resilience/failure-design-and-flow-control.md` |
| Progress guarantees, deadlock, race conditions, concurrency correctness | `terms/systems/concurrency-and-progress.md` |
| Replicas, consistency, consensus, distributed correctness | `terms/systems/consistency-and-distribution.md` |
| Tail latency, queues, bottlenecks, saturation, resource behavior | `terms/systems/performance-and-resource-flow.md` |
| Empty evidence, misleading metrics, false positives, measurement traps | `terms/logic-and-measurement/truth-evidence-and-metrics.md` |
| Jobs to be done, activation, defaults, capability growth, friction, product quality | `terms/product-and-evolution/product-judgment-and-adoption.md` |
| Compatibility, contracts, rollout, deprecation, software evolution | `terms/product-and-evolution/contracts-and-change.md` |

The master index is `terms/README.md`.

## How to answer with this skill

For each selected concept, use this compact shape:

- **Name** — plain-language definition.
- **Why it matters here** — connect it to the user's concrete surface or invariant.
- **Diagnostic** — the question that reveals whether the concept is present or violated.
- **Move** — the design/engineering action to take.
- **Verify** — the observable test, measurement, or user-facing evidence.

If the user asks for a review, report findings in terms of user impact or system invariant first, then name the concept. If the user asks for implementation, use the concept to shape the implementation, but follow the target project's own conventions and specialist skills.

## Source posture

The initial seed was inspired by a public X post collecting twelve terms. This glossary uses original explanations rather than republishing those cards. See `references/seed-12-words.md` and `references/sources-and-influences.md`.
