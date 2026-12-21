# 05_process_map_truth — 10-Layer Map & Solid-vs-Dotted Truth Law

## Job
Generate Excalidraw v2 map: SOLID=10/10 verified, DOTTED=0-9/10 honest gap. (Mode: `A1`).

## Inputs
- `../04_scoring_0_1000/out/check.md` (must start with `pass`)
- `../04_scoring_0_1000/out/output.json`

## Process
1. Verify previous layer `check.md` starts with `pass` (strict `PATH_CONTRACT.json` order).
2. Execute `python3 05_process_map_truth/run.py --goal "<GOAL>" --out-dir 05_process_map_truth/out`.

## Outputs
- `05_process_map_truth/out/output.json`
- `05_process_map_truth/out/check.md` (first line: `pass` or `fail: <reason>`)

## Check
`check.md` first line MUST equal `pass`.

## Human gate
Layer `09_gate_d_release` always pauses with `send_executed=false` until human `SEAL_APPROVE`.

## What NOT to Load
Do not load unrelated layers or full archive dumps; stay under 8,000 tokens.
