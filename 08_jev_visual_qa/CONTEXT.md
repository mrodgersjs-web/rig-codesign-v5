# 08_jev_visual_qa — System-1 Jev & Visual QA Gate

## Job
Run optional typed Jev / hosted Jev Image checks; fail closed without faking verdicts. (Mode: `A2`).

## Inputs
- `../07_ralph_loop_pro/out/check.md` (must start with `pass`)
- `../07_ralph_loop_pro/out/output.json`

## Process
1. Verify previous layer `check.md` starts with `pass` (strict `PATH_CONTRACT.json` order).
2. Execute `python3 08_jev_visual_qa/run.py --goal "<GOAL>" --out-dir 08_jev_visual_qa/out`.

## Outputs
- `08_jev_visual_qa/out/output.json`
- `08_jev_visual_qa/out/check.md` (first line: `pass` or `fail: <reason>`)

## Check
`check.md` first line MUST equal `pass`.

## Human gate
Layer `09_gate_d_release` always pauses with `send_executed=false` until human `SEAL_APPROVE`.

## What NOT to Load
Do not load unrelated layers or full archive dumps; stay under 8,000 tokens.
