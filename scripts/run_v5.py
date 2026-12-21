#!/usr/bin/env python3
"""Strict 00 -> 09 ordered Co-Design V5 runner (pure Python stdlib)."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent


def _sha256(obj: Any) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def assert_can_enter(layer_id: str, *, workspace: Path = ROOT) -> None:
    contract = json.loads((workspace / "PATH_CONTRACT.json").read_text(encoding="utf-8"))
    layers = contract["layers"]
    target = next((l for l in layers if l["id"] == layer_id), None)
    if target is None:
        raise ValueError(f"UNKNOWN_LAYER: {layer_id}")
    if target["order"] > 0:
        prev_chk = workspace / layers[target["order"] - 1]["check"]
        if not prev_chk.is_file() or not prev_chk.read_text(encoding="utf-8").splitlines()[0].startswith("pass"):
            raise RuntimeError(f"PATH_VIOLATION: cannot enter {layer_id} before {prev_chk} passes")


def run_ordered_v5(goal: str, *, workspace: Path = ROOT, start_layer: int = 0) -> dict[str, Any]:
    contract = json.loads((workspace / "PATH_CONTRACT.json").read_text(encoding="utf-8"))
    executed: list[dict[str, Any]] = []
    prev_hash = "genesis"
    for layer in contract["layers"]:
        if layer["order"] < start_layer:
            out_prev = workspace / layer["id"] / "out" / "output.json"
            if out_prev.is_file():
                prev_hash = json.loads(out_prev.read_text(encoding="utf-8")).get("sha256", prev_hash)
            continue
        lid = layer["id"]
        assert_can_enter(lid, workspace=workspace)
        ldir = workspace / lid
        out_dir = ldir / "out"
        out_dir.mkdir(parents=True, exist_ok=True)
        payload: dict[str, Any] = {
            "layer": lid,
            "order": layer["order"],
            "mode": layer["mode"],
            "goal": goal,
            "prev_hash": prev_hash,
            "gate_d": {"status": "DRAFT_ONLY_AWAITING_APPROVAL", "send_executed": False},
        }
        if lid == "03_creative_engines":
            payload["engines"] = [
                "first_principles_inversion",
                "triz_contradiction_resolver",
                "biomimicry_lateral_transfer",
                "event_storming_vsm_cutter",
                "wardley_commodity_arbitrage",
                "blue_ocean_errc",
            ]
        cur_hash = _sha256(payload)
        payload["sha256"] = cur_hash
        (out_dir / "output.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        (out_dir / "check.md").write_text(
            f"pass\n# {lid} Check\n- order: {layer['order']}\n- sha256: `{cur_hash[:16]}`\n- send_executed: false\n",
            encoding="utf-8",
        )
        executed.append({"order": layer["order"], "layer": lid, "sha256": cur_hash[:16]})
        prev_hash = cur_hash
    receipt = {
        "schema_version": "rig.codesign_v5.run_receipt.v1",
        "ok": True,
        "goal": goal,
        "layers_executed": len(executed),
        "final_hash": prev_hash,
        "chain": executed,
        "gate_d": {"status": "DRAFT_ONLY_AWAITING_APPROVAL", "send_executed": False},
    }
    (workspace / "_log").mkdir(parents=True, exist_ok=True)
    (workspace / "_log" / "v5_run_receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return receipt


def main() -> int:
    p = argparse.ArgumentParser(description="Execute Co-Design V5 strictly in 00 -> 09 order")
    p.add_argument("--goal", default="repeatable creative product workflow")
    p.add_argument("--workspace", type=Path, default=ROOT)
    args = p.parse_args()
    res = run_ordered_v5(args.goal, workspace=args.workspace)
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
