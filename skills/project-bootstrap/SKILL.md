---
name: project-bootstrap
description: Start any new software project before scaffolding, even with no repository or AGENTS.md. Applies to apps, APIs, websites, CLI tools, MVPs and Arabic requests such as أنشئ مشروع or ابغى تطبيق. Use for the first implementation after planning approval.
---

# Start before the first feature

1. Respect analysis-only requests. For implementation, inspect workspace rules, manifests and existing code before choosing a template. Never overwrite an existing project. Capture target platforms, delivery scope, data ownership, release expectations and what will prove success.
2. Select a stack-specific workflow now. For React Native, Expo or an Android/iOS app using React, load react-native-foundation before scaffolding. Web UI can use the web plan. For other stacks identify the native build and test commands. Resolve routine choices autonomously when delegated.
3. Sketch the smallest working vertical slice. Name the entry point, feature owners, reusable interface elements, business rules and storage/API boundaries. Record these choices in the new project's AGENTS.md alongside actual commands, reusing existing rules. Scale to project size. Avoid empty framework layers.
4. Configure type checks where supported, formatting, lint, focused tests and a reproducible build. Wire the checks into one local command and CI when available. Run a failing fixture to show the architecture rule catches the intended regression, then the passing slice. Do this before duplicating the pattern.
5. For each feature trace acceptance criteria to tests. Review the final diff separately for missing cases, duplicated UI, data loss and accidental secrets. Report what passed, failed or never ran. Preserve requested production scope even under time pressure. Distinguish a local preview from a connected release.

## Evidence

Include the selected structure, verification commands and outstanding release risks in the project notes. Never mark a skipped gate as passed.
