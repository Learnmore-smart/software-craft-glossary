<div align="center">
  <img src="assets/hero.svg" alt="Software Craft Glossary animated hero" width="100%" />

  <br />

  <img src="https://img.shields.io/badge/terms-159-38e1c6?style=for-the-badge&labelColor=081122" alt="159 terms" />
  <img src="https://img.shields.io/badge/format-agent%20skill-8c75ff?style=for-the-badge&labelColor=081122" alt="Agent skill format" />
  <img src="https://img.shields.io/badge/license-MIT-5fd8ff?style=for-the-badge&labelColor=081122" alt="MIT license" />

  <br /><br />

  <strong>A precise vocabulary for building software that feels better, fails better, measures better, and evolves better.</strong>
</div>

<br />

## What this is

**Software Craft Glossary** is both:

1. a human-readable lexicon of **159 named software-craft concepts**, and
2. an installable agent skill that helps AI coding assistants choose the right concept at the right moment.

It starts from twelve ideas popularized in a public X post — coyote time, hitstop, optimistic UI, linearizability, and friends — then expands them into a broader working vocabulary across UX, interaction feel, copy clarity, visual consistency, resilience, distributed systems, performance, measurement, product judgment, and product evolution.

The point is not jargon. The point is compression: a good name lets a team see a tradeoff that would otherwise remain invisible.

> “Why does this feel slow?” becomes **perceived latency**.<br />
> “Why did my click not count?” becomes **coyote time** or **input buffering**.<br />
> “Why did the page jump?” becomes **layout shift**, **reserved space**, or **hydration shift**.<br />
> “Why did every test pass but nothing was tested?” becomes **vacuously true**.

## Explore the glossary

| Domain | File | What it helps you see |
|---|---|---|
| UX perception | [`terms/ux/perception-and-cognition.md`](terms/ux/perception-and-cognition.md) | perceived speed, attention, mental models, affordances |
| Interaction & motion | [`terms/ux/interaction-and-motion.md`](terms/ux/interaction-and-motion.md) | physicality, interruption, velocity, impact, smoothness |
| Input forgiveness | [`terms/ux/input-forgiveness-and-errors.md`](terms/ux/input-forgiveness-and-errors.md) | mistiming, typos, undo, validation, destructive actions |
| Navigation | [`terms/ux/navigation-and-information-architecture.md`](terms/ux/navigation-and-information-architecture.md) | findability, labels, hierarchy, orientation |
| Async UX | [`terms/ux/async-states-and-feedback.md`](terms/ux/async-states-and-feedback.md) | loading, optimism, rollback, stale data, reconciliation |
| Layout stability | [`terms/ux/layout-stability.md`](terms/ux/layout-stability.md) | CLS, content jumping, reserved space, font/hydration shifts |
| Visual consistency | [`terms/ux/visual-consistency-and-density.md`](terms/ux/visual-consistency-and-density.md) | hierarchy, tokens, alignment, radii, density |
| Copy clarity | [`terms/ux/copy-and-content-clarity.md`](terms/ux/copy-and-content-clarity.md) | microcopy, labels, action language, scanability |
| Accessibility | [`terms/ux/accessibility-and-inclusion.md`](terms/ux/accessibility-and-inclusion.md) | keyboard, focus, reduced motion, color independence |
| Resilience | [`terms/resilience/failure-design-and-flow-control.md`](terms/resilience/failure-design-and-flow-control.md) | partial failure, timeouts, retries, backpressure |
| Concurrency | [`terms/systems/concurrency-and-progress.md`](terms/systems/concurrency-and-progress.md) | safety, liveness, deadlock, races, starvation |
| Distribution | [`terms/systems/consistency-and-distribution.md`](terms/systems/consistency-and-distribution.md) | linearizability, consensus, quorum, split brain |
| Performance | [`terms/systems/performance-and-resource-flow.md`](terms/systems/performance-and-resource-flow.md) | tail latency, queues, saturation, bottlenecks |
| Measurement | [`terms/logic-and-measurement/truth-evidence-and-metrics.md`](terms/logic-and-measurement/truth-evidence-and-metrics.md) | false positives, denominators, bias, metric traps |
| Product judgment | [`terms/product-and-evolution/product-judgment-and-adoption.md`](terms/product-and-evolution/product-judgment-and-adoption.md) | jobs, activation, defaults, capability, friction |
| Evolution | [`terms/product-and-evolution/contracts-and-change.md`](terms/product-and-evolution/contracts-and-change.md) | compatibility, contracts, rollout, deprecation |

The compact index is in [`terms/README.md`](terms/README.md).

## Use it as an agent skill

The repository root is the skill folder: `SKILL.md` lives at the top level.

### Devin CLI — project skill

```bash
mkdir -p .devin/skills
git clone https://github.com/Learnmore-smart/software-craft-glossary .devin/skills/software-craft-glossary
```

### Devin CLI — global skill on Windows

```powershell
New-Item -ItemType Directory -Force "$env:APPDATA\devin\skills" | Out-Null
git clone https://github.com/Learnmore-smart/software-craft-glossary "$env:APPDATA\devin\skills\software-craft-glossary"
```

### Other agents

Copy or clone the folder wherever your agent reads skills — for example `.agents/skills/software-craft-glossary` in a project that follows the `.agents` skill convention. No build step is required.

Once installed, ask for things like:

```text
Review this loading flow through the software-craft-glossary lens.
```

```text
Use the glossary to diagnose why this interface feels slow.
```

```text
Which glossary concepts apply to this checkout form?
```

```text
Audit this page for layout stability and async-state problems.
```

## The entry shape

Every term follows the same practical skeleton:

```text
Meaning  → what it means in plain language
Use      → when it is the right lens
Ask      → the diagnostic question
Moves    → what to design or implement
Verify   → how to observe or test it
Adjacent → nearby terms it can be confused with
```

That structure makes the glossary useful for design reviews, implementation planning, incident analysis, architecture discussions, documentation, and agent prompts.

## Scope and source posture

The project was inspired by Vineer Pasam’s illustrated post of Lauren/@poteto’s “12 words that change how you build software”:

<https://x.com/vineerpasam/status/2128435023389081741>

The original cards were transcribed during research to understand them accurately, but this repository intentionally uses original explanations rather than republishing the cards. See [`references/seed-12-words.md`](references/seed-12-words.md) and [`references/sources-and-influences.md`](references/sources-and-influences.md).

## Validate the repository

```bash
python3 scripts/validate.py
# or on Windows: py -3 scripts/validate.py
```

The validator checks the skill frontmatter, required files, entry structure, duplicate terms, local Markdown links, and README asset references.

## Contributing

Contributions are welcome, especially precise additions, counterexamples, better verification notes, and carefully sourced concepts. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening a pull request.

<br />

<div align="center">
  <img src="assets/devin-logo.png" alt="Devin logo" width="72" />
  <br />
  <strong>Made with Devin · SWE 2.1 Max</strong>
  <br />
  <sub>Devin and the Devin logo are used here as build attribution.</sub>
</div>
