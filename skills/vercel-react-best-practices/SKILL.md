---
name: vercel-react-best-practices
description: "Use when evaluating React or Next.js performance, data fetching, JavaScript bundles, re-render behavior and async waterfalls."
---

# vercel-react-best-practices

Review parallelization of independent fetches, client/server boundaries, bundle imports and code splitting, cache semantics, Suspense, rerender causes and performance measurement. Treat framework-version-dependent patterns as candidates to verify against the project's dependencies.

## Source and scope

Independently authored integration notes based on the reviewed Orbit Audit Suite at commit `db14d72bd58141f66157691ca5c69662123c51d6`.
Reference: https://github.com/recusive/orbit-plugin/tree/db14d72bd58141f66157691ca5c69662123c51d6/skills/vercel-react-best-practices
Upstream project's plugin manifest declares MIT licensing; this file does not reproduce the original skill instructions.

Follow the target project's own README, AGENTS.md, existing design system and coding conventions. Use only relevant guidance; do not assume a Tauri/Rust or specific React stack. Do not invent code observations, test results, performance metrics or available tools.
