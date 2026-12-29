# Visual QA

## Evidence

- Run app/build and check every changed flow. Capture full and targeted views at actual viewport sizes. For web, use representative narrow and wide sizes (e.g. 390 and 1440 CSS pixels); for native use realistic device/simulator sizes.
- Compare rendered results against the project's DESIGN.md and the brief, not against another brand's screenshot. Inspect each changed screen and state at normal size.
- For existing applications, establish a baseline first when possible. For responsive work, verify intermediate breakpoints, long content, overflow, sorting/pagination and overlays where relevant.
- Verify interaction via mouse/keyboard or native touch. No inert controls, broken routes, or mock success messages unless explicitly requested.

## Review checklist

- [ ] Hierarchy: core task and primary action clear; unnecessary decorative copy removed.
- [ ] Layout: consistent margins/spacing/alignment; no clipping/overflow; coherent grouping.
- [ ] Branding: original identity; licensed/original visuals; semantic palette and typography consistent.
- [ ] Components: shared variants; all applicable loading, empty, error, disabled, pressed, focus and success states.
- [ ] Accessibility: legible labels, contrast, keyboard focus/order, names/roles, form errors, sufficient touch targets and reduced motion.
- [ ] RTL/localization: actual long Arabic text, direction-aware layout, mixed-script numeric/date content and icon direction; LTR regression check.
- [ ] Native behavior where applicable: safe areas, keyboards, system font scaling, scrolling and navigation.
- [ ] Functional verification: data transitions, actions, dialogs and confirmations work; no intentional data mutations beyond the authorized task.
- [ ] Engineering: relevant scripts/build/tests/lint/type checks run; no unrelated churn.

Fix issues and render again. Report which checks were performed, failures, and unavailable checks. Do not claim compliance or flawless implementation from an automated contrast check alone.
