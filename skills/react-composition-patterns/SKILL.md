---
name: react-composition-patterns
description: "Refactor shared React components with complex variants or repeated markup."
---

# react-composition-patterns

1. List consumers and identify stable behavior, state ownership and varying content. Check installed React version and existing patterns.

2. Prefer children or named slots for replaceable content. Use coordinated subcomponents only for shared state. Preserve controlled APIs, refs and accessible names. Migrate one caller before expanding.

3. Run type checks and interaction tests on old and new consumers. Show usage before and after and explain any API change.
