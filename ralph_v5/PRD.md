# Co-Design V5 — Ralph Loop Pro PRD (Read-Only)

## Task 1: Execute 00 -> 09 Path Lock on a User Goal
Run `python3 scripts/run_v5.py --goal "<GOAL>"` and confirm all 10 `out/check.md` files start with `pass`.

## Task 2: Verify Cold-Walk Order & Folder Integrity
Run `python3 scripts/verify_order.py` and confirm `10/10` layers and `AGENTS.md < 60` lines.

## Task 3: Run Unit Test Suite
Run `python3 -m unittest discover -s tests -v` and confirm `0` failures.
