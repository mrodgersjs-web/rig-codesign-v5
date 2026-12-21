# Co-Design V5 — Public v1.0 Architecture Router

Deterministic, creative, path-locked workflow design engine (ICM-Architect + 6 Creative Engines + 0–1000 Rubric + 10-Layer Map + Ralph Loop Pro).

## Single Ordered Entrypoint
```bash
python3 scripts/run_v5.py --goal "<YOUR GOAL>"
```

## Strict 10-Layer Order (`PATH_CONTRACT.json` — Never Skip)
| Layer | Folder | Mode | Purpose |
|---:|---|---|---|
| `0` | [00_intent_onboarding/](00_intent_onboarding/CONTEXT.md) | `A1` | Intent, Goal Spec & Preflight Check |
| `1` | [01_osint_harvest/](01_osint_harvest/CONTEXT.md) | `A1` | OSINT Harvest, License Gate & Cache |
| `2` | [02_evidence_sot/](02_evidence_sot/CONTEXT.md) | `A1+A3` | Single-Source-of-Truth Synthesis |
| `3` | [03_creative_engines/](03_creative_engines/CONTEXT.md) | `A1` | 6-Engine Creative Synthesis Lab |
| `4` | [04_scoring_0_1000/](04_scoring_0_1000/CONTEXT.md) | `A1` | 0-1000 Criteria Rubric & Prior Scoring |
| `5` | [05_process_map_truth/](05_process_map_truth/CONTEXT.md) | `A1` | 10-Layer Map & Solid-vs-Dotted Truth Law |
| `6` | [06_red_team_scenarios/](06_red_team_scenarios/CONTEXT.md) | `A1` | Adversarial Red-Team & 100 Scenarios |
| `7` | [07_ralph_loop_pro/](07_ralph_loop_pro/CONTEXT.md) | `A1` | Ralph Loop Pro Fresh-Context Queue |
| `8` | [08_jev_visual_qa/](08_jev_visual_qa/CONTEXT.md) | `A2` | System-1 Jev & Visual QA Gate |
| `9` | [09_gate_d_release/](09_gate_d_release/CONTEXT.md) | `HUMAN_GATE` | Human Gate-D & Release Close |

## Verify & Ralph Loop Pro
- **Test suite:** `python3 -m unittest discover -s tests -v`
- **Cold-walk order check:** `python3 scripts/verify_order.py`
- **Ralph Loop Pro:** [ralph_v5/PRD.md](ralph_v5/PRD.md) · [ralph_v5/progress.txt](ralph_v5/progress.txt) · [ralph_v5/prompt.md](ralph_v5/prompt.md)
- **Ledger:** [_log/LOOP-LEDGER.md](_log/LOOP-LEDGER.md)
