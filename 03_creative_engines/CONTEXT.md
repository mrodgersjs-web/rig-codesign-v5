# 03_creative_engines — 6-Engine Creative Synthesis Lab

## Job
First-Principles Inversion, TRIZ, Biomimicry, Event Storming/VSM, Wardley, Blue Ocean ERRC. (Mode: `A1`).

## Inputs
- `../02_evidence_sot/out/check.md` (must start with `pass`)
- `../02_evidence_sot/out/output.json`

## Process
1. Verify previous layer `check.md` starts with `pass` (strict `PATH_CONTRACT.json` order).
2. Execute `python3 03_creative_engines/run.py --goal "<GOAL>" --out-dir 03_creative_engines/out`.

## Outputs
- `03_creative_engines/out/output.json`
- `03_creative_engines/out/check.md` (first line: `pass` or `fail: <reason>`)

## Check
`check.md` first line MUST equal `pass`.

## Human gate
Layer `09_gate_d_release` always pauses with `send_executed=false` until human `SEAL_APPROVE`.

## What NOT to Load
Do not load unrelated layers or full archive dumps; stay under 8,000 tokens.
