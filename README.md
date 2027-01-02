# agent-skills
Reusable AI agent skills for writing, development, and productivity.

[Web project plan](PLAN.md)

## Starting a new project

With GitHub discovery enabled, select project-bootstrap before creating files and react-native-foundation for React Native or Expo. For manual installs include both skills and skill-router, including their subdirectories. Hosts must load these workflows for routing to apply. CI enforcement starts after the check is wired into the target project.

## Skill catalog

- [Selection sheet standard](skills/mobile-design/references/selection-sheets.md) for mobile and responsive web, including single selection, staged filters and dismissal.

- [design-review-loop](skills/design-review-loop/SKILL.md) — web and mobile reference parity, Impeccable integration, density and regression tests.

- [mobile-design](skills/mobile-design/SKILL.md)
- [ui-ux-pro-max](skills/ui-ux-pro-max/SKILL.md)
- [react-native-design](skills/react-native-design/SKILL.md)
- [mobile-android-design](skills/mobile-android-design/SKILL.md)
- [expo-ui](skills/expo-ui/SKILL.md)
- [agent-device](skills/agent-device/SKILL.md)
- [mobile-design-quality-gate](skills/mobile-design-quality-gate/SKILL.md)

- [expo-web-to-native](skills/expo-web-to-native/SKILL.md)
- [expo-design-system](skills/expo-design-system/SKILL.md)
- [expo-native-ui](skills/expo-native-ui/SKILL.md)
- [expo-router](skills/expo-router/SKILL.md)
- [expo-data-fetching](skills/expo-data-fetching/SKILL.md)
- [expo-animation](skills/expo-animation/SKILL.md)
- [expo-dev-client](skills/expo-dev-client/SKILL.md)
- [react-native-testing](skills/react-native-testing/SKILL.md)
- [react-native-best-practices](skills/react-native-best-practices/SKILL.md)

- [project-bootstrap](skills/project-bootstrap/SKILL.md)
- [react-native-foundation](skills/react-native-foundation/SKILL.md)

- [accessibility-audit](skills/accessibility-audit/SKILL.md)
- [anti-ai-generic-design](skills/anti-ai-generic-design/SKILL.md)
- [arabic-premium-design](skills/arabic-premium-design/SKILL.md)
- [audit-as-a11y-eng](skills/audit-as-a11y-eng/SKILL.md)
- [audit-as-backend-eng](skills/audit-as-backend-eng/SKILL.md)
- [audit-as-design-eng](skills/audit-as-design-eng/SKILL.md)
- [audit-as-dx-eng](skills/audit-as-dx-eng/SKILL.md)
- [audit-as-frontend-eng](skills/audit-as-frontend-eng/SKILL.md)
- [audit-as-perf-eng](skills/audit-as-perf-eng/SKILL.md)
- [audit-as-prod-readiness](skills/audit-as-prod-readiness/SKILL.md)
- [audit-as-repo-maintainer](skills/audit-as-repo-maintainer/SKILL.md)
- [audit-as-structural-eng](skills/audit-as-structural-eng/SKILL.md)
- [audit-as-ux-eng](skills/audit-as-ux-eng/SKILL.md)
- [design-critique](skills/design-critique/SKILL.md)
- [design-elevation](skills/design-elevation/SKILL.md)
- [design-ops](skills/design-ops/SKILL.md)
- [design-systems](skills/design-systems/SKILL.md)
- [design-system-expert](skills/design-system-expert/SKILL.md) — reference-driven original DESIGN.md, token checks and visual QA.
- [emil-design-engineering](skills/emil-design-engineering/SKILL.md)
- [frontend-design](skills/frontend-design/SKILL.md)
- [full-audit](skills/full-audit/SKILL.md)
- [human-writing-reviewer](skills/human-writing-reviewer/SKILL.md)
- [image-art-direction](skills/image-art-direction/SKILL.md)
- [interaction-design](skills/interaction-design/SKILL.md)
- [journey-mapping](skills/journey-mapping/SKILL.md)
- [landing-page-cro](skills/landing-page-cro/SKILL.md)
- [make-interfaces-feel-better](skills/make-interfaces-feel-better/SKILL.md)
- [react-composition-patterns](skills/react-composition-patterns/SKILL.md)
- [shadcn-workflow](skills/shadcn-workflow/SKILL.md)
- [skill-router](skills/skill-router/SKILL.md)
- [ui-direction-selection](skills/ui-direction-selection/SKILL.md)
- [ux-research](skills/ux-research/SKILL.md)
- [ux-strategy](skills/ux-strategy/SKILL.md)
- [ux-writing](skills/ux-writing/SKILL.md)
- [vercel-react-best-practices](skills/vercel-react-best-practices/SKILL.md)
- [visual-quality-reviewer](skills/visual-quality-reviewer/SKILL.md)
- [web-animation-design](skills/web-animation-design/SKILL.md)
- [web-design-guidelines](skills/web-design-guidelines/SKILL.md)

## Installation

The mobile additions above the Expo migration guides are local checklists. For full third-party assets and scripts, install the upstream variant instead of its same-name checklist in the target workspace. Review the selected source before installation. The device CLI is separate.

```sh
npx skills add https://github.com/irahardianto/awesome-agv --skill mobile-design
npx skills add https://github.com/nextlevelbuilder/ui-ux-pro-max-skill --skill ui-ux-pro-max
npx skills add https://github.com/wshobson/agents --skill react-native-design
npx skills add https://github.com/wshobson/agents --skill mobile-android-design
npx skills add https://github.com/expo/skills --skill expo-ui
npx skills add https://github.com/callstack/agent-device --skill agent-device
```

Copy the individual skill directory into `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. Invoke by name; consult your agent documentation for supported locations.

## Adding skills

Use [the template](templates/SKILL.md) and follow [AGENTS.md](AGENTS.md).
