# Selection sheets

Use one shared bottom sheet for option lists on mobile and compact web layouts. The field owns the value. On a wide screen the same contract can use an anchored popover or dialog. A date picker can use the platform calendar.

## Contract

- Supply a short title, mode, options keyed by stable IDs, committed IDs, optional group labels and search, and callbacks for commit and dismissal. Treat filtered results as a view of the same IDs.
- The trigger shows the current value or a specific prompt. A currency selector belongs inside its balance card, report, filter or transaction. Changing it affects that scope only. Keep the title bar free of a shared currency switch.
- Show a short row title once, a useful secondary value when needed and an accessible selected state. Avoid repeating a currency name as a badge or code. Keep balances aligned and isolate digit direction in RTL. Respect hidden amounts.
- Single selection commits once on row activation and closes. Mark the current item with a check. Always offer a bottom Cancel button (إلغاء).
- Multiple selection starts from a copy of the committed IDs. Toggle checkboxes without closing or updating the underlying view. Keep Apply (تطبيق) and Cancel (إلغاء) visible at the bottom. Show a count if useful. Clear resets the draft only. Empty optional filters mean all.
- Cancel, backdrop, system Back, Escape and swipe dismissal when supported discard the draft. Restore trigger focus and preserve the parent form, scroll position and prior selections. A second opening starts from committed state. Never apply on dismissal.
- Keep one modal surface open. Group simple filters together. For longer lists use search or an in-sheet drill-down with a way back. Preserve hidden selections during search. Handle loading, empty, retry and no matches. Keep the footer above safe areas and keyboard, constrain scrolling to the body, support reduced motion, large text and 48 dp targets. Announce the sheet title and checked state. Contain focus while open.

## Budgeting examples

1. Home currency lives inside the balance card. Account, envelope, report and history scopes are independent. Distinguish currencies on mixed history rows and never sum unlike units.
2. Choose the source account first. For an envelope move use its source envelope. List every active currency with that source's balance, including zero. A currency is selectable regardless of the entered amount. Refresh after changing source. An exchange uses separate source and destination balances. Do not silently convert, erase or swap typed amounts.
3. Validate amounts in the form next to the relevant field. Show insufficient account or envelope funds there. Enforce ledger rules at save. For exchange check distinct currencies and positive amounts outside the picker. Preserve edits on cancel.
4. History uses one Filters button, with independent groups for accounts, currencies, envelopes and transaction types. Match any selected ID within a group and require each nonempty group. Match either side of a transfer or exchange. Count a transaction once. Reset and Apply are distinct actions.

Run the [interaction cases](../examples/selection-sheets.md) before approving a selection flow.
