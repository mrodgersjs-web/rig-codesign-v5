#!/usr/bin/env python3
"""Verify Co-Design V5 folder order, contracts, aliases, and hash chain (pure stdlib)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def verify(workspace: Path = ROOT) -> tuple[bool, list[str]]:
    errs: list[str] = []
    contract = json.loads((workspace / "PATH_CONTRACT.json").read_text(encoding="utf-8"))
    layers = contract["layers"]
    if len(layers) != 10:
        errs.append(f"expected 10 layers, got {len(layers)}")
    if len((workspace / "AGENTS.md").read_text(encoding="utf-8").splitlines()) >= 60:
        errs.append("AGENTS.md >= 60 lines")
    for alias in ("CLAUDE.md", "GEMINI.md"):
        al = (workspace / alias).read_text(encoding="utf-8").splitlines()
        if len(al) != 1 or "AGENTS.md" not in al[0]:
            errs.append(f"{alias} not 1-line alias")
    prev_sha = "genesis"
    for idx, layer in enumerate(layers):
        if layer["order"] != idx:
            errs.append(f"order mismatch at {layer['id']}")
        if not (workspace / layer["contract"]).is_file():
            errs.append(f"missing {layer['contract']}")
        chk = workspace / layer["check"]
        if not chk.is_file() or not chk.read_text(encoding="utf-8").splitlines()[0].startswith("pass"):
            errs.append(f"check failed: {layer['check']}")
        out_j = workspace / layer["id"] / "out" / "output.json"
        if out_j.is_file():
            data = json.loads(out_j.read_text(encoding="utf-8"))
            if data.get("prev_hash") != prev_sha:
                errs.append(f"broken hash chain at {layer['id']}")
            prev_sha = data.get("sha256", "")
            if data.get("gate_d", {}).get("send_executed") is not False:
                errs.append(f"Gate-D violated at {layer['id']}")
    for rf in ("PRD.md", "progress.txt", "prompt.md"):
        if not (workspace / "ralph_v5" / rf).is_file():
            errs.append(f"missing ralph_v5/{rf}")
    return (len(errs) == 0, errs)


def main() -> int:
    ok, errs = verify(ROOT)
    print(json.dumps({"ok": ok, "errors": errs}, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
