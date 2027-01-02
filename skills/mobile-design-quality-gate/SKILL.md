---
name: mobile-design-quality-gate
description: Check mobile UI before implementation and before APK or iOS delivery, including Arabic RTL and visual regression reviews.
---

1. Record the approved reference or describe the assumed design. Map primary routes and preview the navigation, home and deepest form before implementation. Keep the reference available for comparison.
2. Verify shared tokens and components. Check loading, empty, error with retry, populated and disabled states. Check Arabic RTL with long names, numbers and currency. Mirror directional icons only. Check bottom tab labels, selection, scroll restoration, system back, safe areas and keyboard access.
3. Run the candidate build on compact and large viewports. Record OS, dimensions, font scale, locale and revision. Capture each primary screen and the longest form with keyboard open. Inspect actual screenshots beside the reference for hierarchy, clipped effects, overlap, unreadable contrast and missing destinations.
4. Fix defects and recapture the same states. Mark each check PASS, FAIL or UNVERIFIED. A missing required capture leaves visual acceptance unverified. A broken flow or clipped action fails review. Report build status separately. Attach sanitized evidence and list uncovered platforms.

See [acceptance cases](examples/cases.md).

Use design-review-loop. Measure the visible Save rectangle against the actual IME bounds. Compare scroll offsets across tab switches. Inspect screenshots even if every selector passes. Check 20 items, multiline Arabic names, empty states and reduced motion.

For migrations, reconcile the product PARITY.md against the original screens and write handlers. Compare the design and running build separately. Track explicit deferrals and unverified round trips. Block claims of full parity while behavior is missing or unverified.
