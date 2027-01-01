---
name: expo-ui
description: Choose and integrate native controls from @expo/ui in an Expo project.
---

Check the installed SDK, package types, target platforms and runtime before selecting an API. Confirm the control is supported in the actual client. Prefer a supported universal component where behavior matches. Isolate platform-only imports in platform files with a shared value, change, disabled and accessibility contract.

Keep a working React Native fallback on unsupported targets. Test controlled updates, cancellation, focus, localization and theme changes on each claimed platform. Report if a new native build is required.

Original local checklist. For the full upstream skill see [expo/skills](https://github.com/expo/skills).
