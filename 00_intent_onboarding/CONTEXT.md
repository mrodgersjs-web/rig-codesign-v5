# 00_intent_onboarding — Intent, Goal Spec & Preflight Check

## Job
Validate goal, exclusions, skill contracts, and clean environment. (Mode: `A1`).

## Inputs
- Goal passed via `--goal` flag

## Process
1. Verify previous layer `check.md` starts with `pass` (strict `PATH_CONTRACT.json` order).
2. Execute `python3 00_intent_onboarding/run.py --goal "<GOAL>" --out-dir 00_intent_onboarding/out`.

## Outputs
- `00_intent_onboarding/out/output.json`
- `00_intent_onboarding/out/check.md` (first line: `pass` or `fail: <reason>`)

## Check
`check.md` first line MUST equal `pass`.

## Human gate
Layer `09_gate_d_release` always pauses with `send_executed=false` until human `SEAL_APPROVE`.

## What NOT to Load
Do not load unrelated layers or full archive dumps; stay under 8,000 tokens.
