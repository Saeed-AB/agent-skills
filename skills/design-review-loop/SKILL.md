---
name: design-review-loop
description: Review and implement approved web or native designs, including RTL, animated prototypes, list density and visual regression. Use with Impeccable when available.
---

1. Read the actual product, approved screens and repository instructions. Record routes, tasks, constraints, states and intentional changes. A later approval overrides earlier references only where they differ.
2. Before a new direction, compare alternatives with the same data. For approved work proceed directly. Preview home, list, detail, the deepest form and its result together. Use synthetic data.
3. Follow the [Impeccable workflow](references/impeccable.md). Check the first viewport, hierarchy, language, contrast, density, touch or keyboard paths and motion. Preserve product behavior when the prototype omits a feature.
4. Implement reusable tokens and components. Preserve focus, back, drafts and tab position. Animate meaningful state changes and honor reduced motion.
5. Exercise the [acceptance cases](examples/cases.md). Compare real captures against the approved design. Fix, recapture identical states, then check adjacent flows. Stop when verified or report specific blockers. Avoid cosmetic churn to improve a score.
6. Report build, functional and visual results separately as PASS, FAIL or UNVERIFIED. Include revision, viewport, font scale, locale, evidence and known gaps. Never expose private data.

Review selection sheets on mobile and compact web using the mobile-design selection sheet standard. Check field-local scope, single commit, multiple draft, Apply, bottom Cancel, Back and keyboard behavior.

For migrations, reconcile the product PARITY.md against the original screens and write handlers. Compare the design and running build separately. Track explicit deferrals and unverified round trips. Block claims of full parity while behavior is missing or unverified.
