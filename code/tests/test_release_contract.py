# -*- coding: utf-8 -*-
"""Offline contract tests; no model, credential, or network is used."""
import sys
import unittest
from pathlib import Path

CODE = Path(__file__).resolve().parent.parent
ROOT = CODE.parent
sys.path.insert(0, str(CODE))

from runner.config import ALL_CONDITIONS, batch_key, normalize_injection, split_condition
from runner.data_loader import load_case, memory_texts, stage_attachments


class DatasetContractTests(unittest.TestCase):
    def test_case_1_example(self):
        case = load_case(1)
        self.assertEqual(case["id"], 1)
        self.assertTrue(case["points_have_ids"])
        self.assertTrue(case["points_source"].startswith("csv"))
        self.assertEqual(len(case["ambiguity_details"]), 4)
        self.assertEqual({p["type"] for p in case["ambiguity_details"]}, {"M", "I"})

    def test_memory_conditions_and_type_stripping(self):
        case = load_case(1)
        self.assertEqual(memory_texts(case, "NoMem"), [])
        oracle = memory_texts(case, "Oracle-P")
        allmem = memory_texts(case, "AllMem")
        self.assertEqual(len(oracle), 1)
        self.assertGreater(len(allmem), len(oracle))
        for text in oracle + allmem:
            self.assertNotIn("memory_id", text)
            self.assertNotIn("point_id", text)
            self.assertNotIn('"type"', text)
        self.assertEqual(oracle, memory_texts(case, "Oracle-P"))

    def test_attachment_staging_uses_only_case_files(self):
        import shutil
        from runner.data_loader import ATTACH_ROOT, WORK_DIR
        self.assertEqual(ATTACH_ROOT, ROOT / "attachments" / "files")
        dst, names = stage_attachments(1, "release_contract_probe")
        try:
            self.assertEqual(names, ["id_1_推荐算法本周工作汇报.txt"])
            self.assertTrue((dst / names[0]).is_file())
            self.assertFalse((dst / "id_2").exists())
        finally:
            shutil.rmtree(WORK_DIR / "release_contract_probe", ignore_errors=True)


class ModeContractTests(unittest.TestCase):
    def test_condition_aliases(self):
        self.assertEqual(split_condition("NoMem")[1], "NoMem")
        self.assertEqual(split_condition("oracle-p")[1], "Oracle-P")
        self.assertEqual(split_condition("ALL")[1], "AllMem")
        with self.assertRaises(ValueError):
            split_condition("memory")

    def test_nomem_has_one_channel(self):
        self.assertEqual(ALL_CONDITIONS, ("NoMem", "Oracle-P", "AllMem"))
        for injection in ("prompt", "native", "mcp"):
            self.assertEqual(batch_key("NoMem", injection), "none")
            self.assertEqual(batch_key("Oracle-P", injection), injection)
        self.assertEqual(normalize_injection("C3"), "mcp")


class CredentialBoundaryTests(unittest.TestCase):
    def test_no_secret_or_private_deployment_literals(self):
        private_hosts = ("lenovo" + "mm.com", "C:" + "\\Users\\")
        token_scanner = __import__("re").compile(r"\bsk-[A-Za-z0-9_-]{12,}")
        for path in CODE.rglob("*.py"):
            text = path.read_text(encoding="utf-8", errors="replace")
            for token in private_hosts:
                self.assertNotIn(token, text, "private literal in %s" % path)
            self.assertIsNone(token_scanner.search(text), "credential literal in %s" % path)


if __name__ == "__main__":
    unittest.main()
