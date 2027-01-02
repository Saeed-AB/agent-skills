# Example acceptance cases for a budget app

- An expense needs a category. Verify archived categories remain readable in history and excluded categories affect reporting without changing ledger balances.
- For an income of 100,000 reserve 20,000 fixed. Apply 60% and 30% to 80,000. Expect 48,000 and 24,000, leaving 8,000 unallocated. Change the total to 120,000. Expect 60,000, 30,000 and 10,000 remaining, with just one deposit.
- Change a note and confirm the exact recipe, source, exclusion flag and original ledger lines survive. Load a legacy income without a recipe and infer fixed values from non-system envelopes.
- Skip a fixed item in another currency with visible feedback. Keep percentage items. Check fractional minor units, limits, negative balances and duplicate submission.
- If shortage funding is deferred, test that the warning remains and no shortcut initiates funding. A regular user-initiated transfer must still work.
