import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load(rel: str, name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


rv5 = _load("scripts/run_v5.py", "t_rv5")
vo = _load("scripts/verify_order.py", "t_vo")


class TestCoDesignV5(unittest.TestCase):
    def test_ordered_10_layer_execution_and_replay(self) -> None:
        r1 = rv5.run_ordered_v5("public v1 workflow")
        r2 = rv5.run_ordered_v5("public v1 workflow")
        self.assertEqual(r1["layers_executed"], 10)
        self.assertEqual(r1["final_hash"], r2["final_hash"])
        self.assertFalse(r1["gate_d"]["send_executed"])
        ok, errs = vo.verify(ROOT)
        self.assertTrue(ok, errs)

    def test_blocks_skipping_failed_layer(self) -> None:
        r = rv5.run_ordered_v5("test skip guard")
        self.assertTrue(r["ok"])
        chk2 = ROOT / "02_evidence_sot" / "out" / "check.md"
        orig = chk2.read_text(encoding="utf-8")
        try:
            chk2.write_text("fail: simulated error\n", encoding="utf-8")
            with self.assertRaises(RuntimeError):
                rv5.run_ordered_v5("should block", start_layer=3)
            with self.assertRaises(RuntimeError):
                rv5.assert_can_enter("03_creative_engines", workspace=ROOT)
        finally:
            chk2.write_text(orig, encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
