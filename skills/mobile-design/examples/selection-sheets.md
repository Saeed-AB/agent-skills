# Selection sheet checks

Use fictional records. Run both single and multiple modes.

| Action | Expected result |
| --- | --- |
| Open, choose one row, reopen | Exactly one commit. The chosen value is checked. Cancel leaves it intact. |
| Toggle two values, hide one with search, apply | Both IDs survive. Reopening restores them. |
| Toggle, clear, then dismiss via Cancel, backdrop or system Back | Prior selection remains. The page has not moved. On web also test Escape and focus return. |
| Change a home card currency, open a transaction, switch the source | No page-wide change. Source balances refresh. A zero balance stays selectable. |
| Enter an amount above the account or envelope balance | Explanation by the amount, no disabled currency row, no invalid save. |
| Exchange between two accounts | Each currency sheet shows its own account balances. Editing a currency preserves amounts. Equal currencies produce a form error. |
| Filter by two accounts, a currency and an envelope | OR within groups, AND across groups. A matching exchange appears once. Empty groups impose no limit. |
| Try a long Arabic label and 20 options at 360 dp, 125% text, keyboard open | Reachable rows and footer, clear selected state and no clipped amounts. Check hidden balances and reduced motion too. |
