---
name: shadcn-workflow
description: "Select, integrate and test shadcn/ui components in React projects."
---

# shadcn-workflow

1. Inspect package manager, components.json, aliases, styling tokens, primitives and existing usage. Search project components first, then the configured shadcn registry. Check actual dependencies and registry provenance before adding code.

2. Reuse an existing wrapper. If none fits, inspect the candidate and dependencies, add only the missing primitive through the project CLI when permitted, then expose it through the shared UI layer. Never overwrite local customizations or initialize an existing app blindly.

3. Check keyboard navigation, focus return, RTL and theme variants. Report reused paths, changed dependencies and any registry access gap.
