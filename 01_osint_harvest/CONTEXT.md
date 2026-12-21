# 01_osint_harvest — OSINT Harvest, License Gate & Cache

## Job
Collect evidence with ISO dates, SPDX fail-closed gating, and dual SHA-256 cache. (Mode: `A1`).

## Inputs
- `../00_intent_onboarding/out/check.md` (must start with `pass`)
- `../00_intent_onboarding/out/output.json`

## Process
1. Verify previous layer `check.md` starts with `pass` (strict `PATH_CONTRACT.json` order).
2. Execute `python3 01_osint_harvest/run.py --goal "<GOAL>" --out-dir 01_osint_harvest/out`.

## Outputs
- `01_osint_harvest/out/output.json`
- `01_osint_harvest/out/check.md` (first line: `pass` or `fail: <reason>`)

## Check
`check.md` first line MUST equal `pass`.

## Human gate
Layer `09_gate_d_release` always pauses with `send_executed=false` until human `SEAL_APPROVE`.

## What NOT to Load
Do not load unrelated layers or full archive dumps; stay under 8,000 tokens.
