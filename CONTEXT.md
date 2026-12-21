# Co-Design V5 — Root Execution Contract

Execute layers strictly `00 -> 09` per [PATH_CONTRACT.json](PATH_CONTRACT.json). Any failed `check.md` halts downstream layers immediately.

## Session Close
1. Rewrite `STATE.md` with current layer status and next step.
2. Append one row (`Miss` / `Use` / `Task`) to `_log/LOOP-LEDGER.md`.
