---
name: react-native-foundation
description: Use before creating React Native or Expo projects and when adding mobile screens, refactoring App.js, reviewing components or shipping Android APK and iOS builds. Matches Arabic requests including تطبيق جوال، رياكت نيتف، اكسبو، أندرويد.
---

# React Native engineering

## Before scaffolding

Apply project-bootstrap principles in the same pass. Respect an existing stack. For new Expo apps default to strict TypeScript and Expo Router, choose versions compatible with the project's SDK, and use the project's package manager. Confirm platform constraints before adding native modules. A request for an APK never waives the architecture checks.

## First slice

- Keep App.tsx or the root layout limited to providers, startup and navigation. Use real navigation with back behavior. Keep routes thin. Put screen composition and feature components under src/features/<feature>, shared primitives under src/components/ui and tokens in src/theme. Adapt paths for src/app. Avoid speculative abstractions.
- Inspect existing components first. Extract shared cards, buttons, typography and field states. Use native primitives, platform accessibility labels, font scaling and safe areas. For Arabic, test RTL, mixed numerals, score order, back navigation and keyboard overlap. Avoid web-only component libraries.
- Keep API and persistence in adapters, subscriptions and screen state in hooks, scoring and validation in pure typed modules. Choose server caching, form and state libraries only when warranted. Keep credentials outside the bundle. Separate fixture data from production storage.
- Build one real screen with loading, empty, error, retry and success behavior as applicable. Test a user action through the component and a domain rule before adding screens.

## Enforce structure

For new projects, review and copy [the check](scripts/check-structure.mjs) into scripts/check-structure.mjs in the mobile package. Add a package script named check:structure running node scripts/check-structure.mjs. Include it in the local verify command and CI before packaging alongside strict type checking, lint and tests. Run from the mobile package root. The check expects Expo Router or App and a src or app tree. Default budgets are 100 nonblank lines for the entry and root layout and 300 for other production files. Adjust deliberately to documented project conventions. Use ESLint for function complexity, explicit any and import boundaries. Do not silently exclude a failing source file.

## Release

Run the project checks, Expo dependency diagnostics for Expo apps, target export, native build, signature verification and device smoke tests where available. Exercise the first launch, offline recovery and a critical workflow. Preserve signing continuity. Report skipped checks, target ABI, backend readiness and tested devices separately. See [acceptance examples](examples/acceptance.md).
