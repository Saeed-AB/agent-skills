# Web to native feature review

Start a versioned PARITY.md in the application repo. Pin the source and mobile revisions. Compare the source implementation, current installed version and proposed design separately. A screenshot cannot establish round-trip data integrity.

## Inventory

Walk each screen, settings panel, secondary sheet, empty state, edit flow, filter and shortcut. Inspect the handlers, domain functions, storage schema, serialization, defaults, permission checks, preferences and tests. Record one behavior per row.

| Web file and behavior | Prototype | Native route and component | Data read and write | Evidence | Status |
| --- | --- | --- | --- | --- | --- |
| Source revision and path | Visible or omitted | Entry and return path | Units, fields, defaults, effects | Test or capture and revision | Implemented, partial, missing, explicitly deferred, or platform specific |

Record a separate verification result for unit, device and connected flows. Use PASS, FAIL or UNVERIFIED. Identify who requested any deferral, its exact boundaries and related behavior that must remain available. A missing prototype control never authorizes removing a source capability.

## Round trips and release

- Compare create, read, edit only a note, edit an amount, cancel, retry and delete against isolated fixtures. Check both stored payload and derived values. Cover historical rows with missing optional metadata, archived items, mixed units, zero, rounding and maximum precision.
- Use the same records across platforms. Confirm that settings, summaries, history, reports and related records agree. Protect user data by avoiding live writes in sample tests.
- Check keyboard and Back, compact and wide screens, scaled RTL text, empty and long lists, reduced motion and failure recovery. Preserve intentional UI changes separately from data rules.
- Reconcile every open row before claiming parity. Report untested features, blockers and deferred items in the release note. Keep the review current on future changes.

Run the [budget example](../examples/parity.md) when applicable.
