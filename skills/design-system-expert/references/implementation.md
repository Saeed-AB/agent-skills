# Implementation guidance

## Web / Next.js / React / shadcn

- Inspect the actual installed component library and architecture. Reuse its theme variables and variants. In Tailwind, map semantic roles to the project's CSS variables rather than baking colors into component classes; preserve the existing version and token format.
- Compose established components for tables, dialogs, sheets, forms, selects, accordions, tabs and pagination. Prefer one shared implementation for equivalent user flows.
- Separate UI state, server state and URL-driven filters where the existing architecture does so. Keep skeleton geometry close to loaded content. Preserve focus and handle scroll during overlays.
- In responsive layouts, prioritize information and actions; avoid horizontal overflow except where an intentional scrollable table needs it. Make dialogs work with smaller viewports.
- Use CSS logical properties and direction-aware alignment. Test actual Arabic labels, mixed Latin/Arabic text, phone numbers, dates and identifiers. Mirror navigation icons when semantic; do not mirror logos or non-directional symbols.
- Prefer meaningful copy, visual hierarchy and predictable spacing over gradients, badges, generic card grids and decorative text. Implement dark mode only if required or already supported.

## React Native / Expo

- Use existing theme system and navigation architecture. Keep safe areas, keyboard avoidance, device insets and system font scaling in mind. Avoid imitating web-only layouts on native screens.
- Use appropriate native controls, platform-aware interaction feedback and accessible labels/roles. Provide adequate touch areas, readable text, and layout resilience on small screens.
- Test LTR and RTL navigation, text wrapping, numeric content, list virtualization where relevant, and reduced motion. Prefer logical start/end styling. Avoid forced language resets without user approval.
- Test actual device or simulator builds where available; distinguish from browser-only previews.

## Optional JSON contrast manifest

Use resolved 6-digit hex colors (opaque only) for the checker; convert any OKLCH/RGB/theme expressions first. Supply theme-specific manifests or check each theme separately. Specify meaningful pairs such as text/background, disabled text when relevant, and visible focus indicators. Typical WCAG contrast thresholds: 4.5:1 normal text; 3:1 qualifying large text and relevant graphical boundaries. The checker validates requested pairs, not complete WCAG compliance.

```json
{
  "colors": {"text":"#172033","surface":"#FFFFFF","focus":"#2563EB"},
  "contrast": [
    {"foreground":"text","background":"surface","minimum":4.5},
    {"foreground":"focus","background":"surface","minimum":3}
  ]
}
```
