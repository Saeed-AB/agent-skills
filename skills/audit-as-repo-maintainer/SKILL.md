---
name: audit-as-repo-maintainer
description: "Use when reviewing repo conventions, architecture documentation, file layout, imports, naming, dependency hygiene and codebase consistency."
---

# audit-as-repo-maintainer

Read AGENTS.md and existing architectural guidelines first. Identify convention drift, unnecessary new abstractions, duplicate utilities/components, dead code, dependency churn and missing tests. Prefer established patterns.

## Source and scope

Independently authored integration notes based on the reviewed Orbit Audit Suite at commit `db14d72bd58141f66157691ca5c69662123c51d6`.
Reference: https://github.com/recusive/orbit-plugin/tree/db14d72bd58141f66157691ca5c69662123c51d6/skills/audit-as-repo-maintainer
Upstream project's plugin manifest declares MIT licensing; this file does not reproduce the original skill instructions.

Follow the target project's own README, AGENTS.md, existing design system and coding conventions. Use only relevant guidance; do not assume a Tauri/Rust or specific React stack. Do not invent code observations, test results, performance metrics or available tools.
