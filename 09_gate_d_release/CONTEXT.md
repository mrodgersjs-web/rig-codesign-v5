# 09_gate_d_release — Human Gate-D & Release Close

## Job
Pause with send_executed=false until explicit SEAL_APPROVE; update STATE.md & ledger. (Mode: `HUMAN_GATE`).

## Inputs
- `../08_jev_visual_qa/out/check.md` (must start with `pass`)
- `../08_jev_visual_qa/out/output.json`

## Process
1. Verify previous layer `check.md` starts with `pass` (strict `PATH_CONTRACT.json` order).
2. Execute `python3 09_gate_d_release/run.py --goal "<GOAL>" --out-dir 09_gate_d_release/out`.

## Outputs
- `09_gate_d_release/out/output.json`
- `09_gate_d_release/out/check.md` (first line: `pass` or `fail: <reason>`)

## Check
`check.md` first line MUST equal `pass`.

## Human gate
Layer `09_gate_d_release` always pauses with `send_executed=false` until human `SEAL_APPROVE`.

## What NOT to Load
Do not load unrelated layers or full archive dumps; stay under 8,000 tokens.
