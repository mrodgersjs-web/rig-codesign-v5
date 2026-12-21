# 06_red_team_scenarios — Adversarial Red-Team & 100 Scenarios

## Job
Block prompt injection, redirects, TTL expiry, tamper, and run 100 scenario checks. (Mode: `A1`).

## Inputs
- `../05_process_map_truth/out/check.md` (must start with `pass`)
- `../05_process_map_truth/out/output.json`

## Process
1. Verify previous layer `check.md` starts with `pass` (strict `PATH_CONTRACT.json` order).
2. Execute `python3 06_red_team_scenarios/run.py --goal "<GOAL>" --out-dir 06_red_team_scenarios/out`.

## Outputs
- `06_red_team_scenarios/out/output.json`
- `06_red_team_scenarios/out/check.md` (first line: `pass` or `fail: <reason>`)

## Check
`check.md` first line MUST equal `pass`.

## Human gate
Layer `09_gate_d_release` always pauses with `send_executed=false` until human `SEAL_APPROVE`.

## What NOT to Load
Do not load unrelated layers or full archive dumps; stay under 8,000 tokens.
