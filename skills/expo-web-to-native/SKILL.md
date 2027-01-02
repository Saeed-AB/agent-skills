---
name: expo-web-to-native
description: Port React websites to native Expo apps.
---

# Port React websites to native Expo apps

Inventory routes, browser globals, auth callbacks, CSS dependencies and data ownership.

Before drawing screens, use the [feature parity checklist](references/parity.md) to track behavior across web, prototype and installed app. Keep the matrix in the product repository. Rerun it before each release candidate.

Extract pure domain functions and compare outputs against web fixtures.

Replace browser navigation, storage and form controls with native adapters.

Prefer native screens when requested.

Use a DOM bridge only if explicitly in scope.

Test back navigation, keyboard, session recovery and an end-to-end write against isolated data.

Local guidance. Upstream reference: https://github.com/expo/skills
