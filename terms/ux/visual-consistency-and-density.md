# UX — Visual consistency and density

Concepts for stable visual identity, hierarchy, alignment, typography, and information density.

### Stable identity

**Meaning.** The visual continuity that tells users they are still looking at the same object, place, or entity across state changes, motion, resizing, and navigation.

**Use.** Cards, rows, tabs, selected objects, shared-element transitions, editing states, and content that transforms or moves.

**Ask.** Can the user tell this is the same object after it opens, moves, loads, mutates, or changes state?

**Moves.** Preserve recognizable anchors such as title, position, shape, color, or thumbnail; transform rather than replace where possible; avoid unnecessary remounts and layout jumps.

**Verify.** Record transitions and test recognition after state changes; inspect DOM or view identity when remounts cause visual discontinuity.

**Adjacent.** Spatial continuity, layout shift, hydration shift, mental model.

### Visual hierarchy

**Meaning.** The ordering of attention created by size, weight, color, spacing, position, and grouping. Strong hierarchy tells users what matters first without relying on instructions.

**Use.** Dense screens, dashboards, forms, marketing pages, settings, error states, and content-heavy interfaces.

**Ask.** Where does the eye go first, and is that the most important action, state, or message?

**Moves.** Establish one clear primary focus, group related information, use contrast and spacing deliberately, demote secondary controls, and avoid competing emphasis.

**Verify.** Run five-second tests, squint tests, and first-click analysis; verify that users can summarize priority and complete the primary task.

**Adjacent.** Information density, content hierarchy, affordance, cognitive load.

### Design tokens

**Meaning.** Named, reusable values for color, spacing, typography, radius, elevation, motion, and other design decisions. Tokens make consistency enforceable across platforms and themes.

**Use.** Design systems, multi-platform products, theming, white-labeling, accessibility variants, and large teams.

**Ask.** Are visual decisions expressed as shared named decisions or copied as one-off literals?

**Moves.** Define semantic tokens over raw values, version them, consume them across platforms, lint against hard-coded drift, and document usage intent.

**Verify.** Scan code for literals and token coverage; compare themes and platforms for consistent semantic behavior.

**Adjacent.** Stable identity, optical alignment, concentric radius, visual hierarchy.

### Optical alignment

**Meaning.** Adjustment based on how shapes visually appear rather than only their geometric measurements. Perfect numeric alignment can still look misaligned because of shape, weight, and negative space.

**Use.** Icons beside text, buttons, avatars, checkboxes, type baselines, hanging punctuation, and visually dense layouts.

**Ask.** Does the element look centered, aligned, and balanced to the eye, even if the bounding box is mathematically aligned?

**Moves.** Tune padding, baselines, icon bounds, and edge compensation for real glyph and shape geometry; test at multiple sizes and zoom levels.

**Verify.** Inspect screenshots at normal scale rather than only measuring boxes; compare perceived alignment across typefaces, icons, and densities.

**Adjacent.** Design tokens, visual hierarchy, information density, tabular numerals.

### Concentric radius

**Meaning.** Nested rounded corners look coherent when their curves share a center relationship. A common rule is outer radius equals inner radius plus the gap between surfaces.

**Use.** Cards inside cards, chips in rows, buttons in panels, media thumbnails, modals, and inset controls.

**Ask.** Do nested rounded corners follow a consistent curve relationship, or do they visually pinch and collide?

**Moves.** Calculate radii from spacing rather than copying one radius everywhere; define radius tokens and component composition rules.

**Verify.** Inspect nested components at multiple sizes, zoom levels, and densities; look for uneven corner gaps or tangent mismatches.

**Adjacent.** Design tokens, optical alignment, stable identity, visual hierarchy.

### Tabular numerals

**Meaning.** Digits designed so each numeral occupies the same advance width. They prevent columns, timers, counters, and changing values from shifting sideways as numbers change.

**Use.** Tables, dashboards, prices, timers, metrics, code-like data, finance, scores, and live-updating values.

**Ask.** Does the layout move when only a digit changes, especially from a narrow 1 to a wider 0 or 8?

**Moves.** Enable tabular or monospace numeral font features for aligned numeric data; reserve width when values animate or stream.

**Verify.** Cycle through changing values and inspect horizontal stability, column alignment, and readability at small sizes.

**Adjacent.** Layout shift, optical alignment, information density, design tokens.

### Information density

**Meaning.** The amount of useful information and control fitted into a visible area. Higher density can speed expert scanning, but only when hierarchy and spacing keep it legible.

**Use.** Dashboards, tables, professional tools, mobile layouts, settings, analytics, and responsive design.

**Ask.** Is the screen dense with signal or merely crowded with low-value chrome, duplication, and noise?

**Moves.** Tune spacing, typography, grouping, and progressive disclosure for the audience; offer density modes when expertise or device size varies widely.

**Verify.** Measure scanning time, error rate, zoom usage, and task completion across expert and novice users at realistic data volumes.

**Adjacent.** Visual hierarchy, progressive disclosure, cognitive load, optical alignment.
