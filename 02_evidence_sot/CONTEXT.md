# 02_evidence_sot — Single-Source-of-Truth Synthesis

## Job
Separate conventional vs unconventional patterns with citations (<=3k tok). (Mode: `A1+A3`).

## Inputs
- `../01_osint_harvest/out/check.md` (must start with `pass`)
- `../01_osint_harvest/out/output.json`

## Process
1. Verify previous layer `check.md` starts with `pass` (strict `PATH_CONTRACT.json` order).
2. Execute `python3 02_evidence_sot/run.py --goal "<GOAL>" --out-dir 02_evidence_sot/out`.

## Outputs
- `02_evidence_sot/out/output.json`
- `02_evidence_sot/out/check.md` (first line: `pass` or `fail: <reason>`)

## Check
`check.md` first line MUST equal `pass`.

## Human gate
Layer `09_gate_d_release` always pauses with `send_executed=false` until human `SEAL_APPROVE`.

## What NOT to Load
Do not load unrelated layers or full archive dumps; stay under 8,000 tokens.
