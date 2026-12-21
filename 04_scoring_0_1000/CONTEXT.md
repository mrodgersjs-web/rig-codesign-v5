# 04_scoring_0_1000 — 0-1000 Criteria Rubric & Prior Scoring

## Job
Score 100 criteria (0-10 each -> 0-1000) with Beta priors & epsilon=0.10 guard. (Mode: `A1`).

## Inputs
- `../03_creative_engines/out/check.md` (must start with `pass`)
- `../03_creative_engines/out/output.json`

## Process
1. Verify previous layer `check.md` starts with `pass` (strict `PATH_CONTRACT.json` order).
2. Execute `python3 04_scoring_0_1000/run.py --goal "<GOAL>" --out-dir 04_scoring_0_1000/out`.

## Outputs
- `04_scoring_0_1000/out/output.json`
- `04_scoring_0_1000/out/check.md` (first line: `pass` or `fail: <reason>`)

## Check
`check.md` first line MUST equal `pass`.

## Human gate
Layer `09_gate_d_release` always pauses with `send_executed=false` until human `SEAL_APPROVE`.

## What NOT to Load
Do not load unrelated layers or full archive dumps; stay under 8,000 tokens.
