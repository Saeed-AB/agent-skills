---
name: visual-quality-reviewer
description: "Verify rendered UI with screenshots and interaction checks before delivery."
---

# visual-quality-reviewer

1. Run the project with its documented command and use available browser tooling. Render 360×800, 768×1024 and 1440×900. Wait for fonts and assets. Capture full pages and critical open states locally.

2. Inspect actual images for hierarchy, overflow, clipped Arabic and contrast. Test Tab, Escape, focus restoration, primary CTA, invalid and success states using mock data. Avoid live submissions.

3. Record viewport, steps, observed behavior and severity. Fix within scope and rerun affected cases. If rendering fails report visual review as blocked, never as passed by static checks.
