---
name: audit-as-perf-eng
description: "Use when reviewing frontend/backend performance, CPU, memory, rendering, network, startup and long-session resource usage."
---

# audit-as-perf-eng

Establish measurement context and performance budgets. Look for waterfalls, rerenders, leaks, repeated subscriptions, expensive parsing, bundle costs, slow data access, unbounded caches and missing cleanup. Distinguish measured findings from hypotheses.

## Source and scope

Independently authored integration notes based on the reviewed Orbit Audit Suite at commit `db14d72bd58141f66157691ca5c69662123c51d6`.
Reference: https://github.com/recusive/orbit-plugin/tree/db14d72bd58141f66157691ca5c69662123c51d6/skills/audit-as-perf-eng
Upstream project's plugin manifest declares MIT licensing; this file does not reproduce the original skill instructions.

Follow the target project's own README, AGENTS.md, existing design system and coding conventions. Use only relevant guidance; do not assume a Tauri/Rust or specific React stack. Do not invent code observations, test results, performance metrics or available tools.
