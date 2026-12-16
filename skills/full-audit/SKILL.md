---
name: full-audit
description: "Use when the user requests a comprehensive review of implementation plans, repository health, code changes or pull requests from multiple engineering perspectives."
---

# full-audit

Identify actual scope (plan, PR, branch, changed files, repo health), examine available evidence, then select relevant lenses from accessibility, frontend, backend, UX, design, architecture, repo maintenance, DX, performance and production readiness. Produce one prioritized report with location, evidence, impact, proposed fix, confidence and verification; explicitly mark untested assertions. Never claim to have run tests or assessed files that are unavailable.

## Source and scope

Independently authored integration notes based on the reviewed Orbit Audit Suite at commit `db14d72bd58141f66157691ca5c69662123c51d6`.
Reference: https://github.com/recusive/orbit-plugin/tree/db14d72bd58141f66157691ca5c69662123c51d6/skills/full-audit
Upstream project's plugin manifest declares MIT licensing; this file does not reproduce the original skill instructions.

Follow the target project's own README, AGENTS.md, existing design system and coding conventions. Use only relevant guidance; do not assume a Tauri/Rust or specific React stack. Do not invent code observations, test results, performance metrics or available tools.
