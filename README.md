# Co-Design V5 (`rig-codesign-v5`)

**MIT-licensed, local-first, 10-layer ICM workflow-design architecture** that keeps coding agents creative, consistent, honest, and strictly on the architected path.

- **Strict 10-Layer Path Lock (`PATH_CONTRACT.json`):** `00_intent_onboarding` → `09_gate_d_release`. No skipping; every stage writes `out/output.json` + `out/check.md`.
- **6 Creative Synthesis Engines:** First-Principles Inversion (`<60s` test), TRIZ, Biomimicry, Event Storming/VSM, Wardley Build-vs-Buy, Blue Ocean ERRC.
- **0–1000 Honest Scoring & Dotted-Line Law:** Solid = `10/10` verified; dotted = `0–9/10` gap.
- **Ralph Loop Pro Ready:** File-based memory in `ralph_v5/{PRD.md,progress.txt,prompt.md}`.
- **Zero External Dependencies:** Pure Python 3 stdlib; zero Docker required.

## Quick Start
```bash
python3 scripts/run_v5.py --goal "build a repeatable product discovery workflow"
python3 scripts/verify_order.py
python3 -m unittest discover -s tests -v
```

## License
MIT — see [LICENSE](LICENSE).
