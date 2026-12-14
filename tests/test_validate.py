import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
ENTRY = ROOT / "dot-local-agent-handoff" / "scripts" / "validate.py"
FIXTURES = ROOT / "examples" / "json"


class ValidateCLI(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.task = json.loads((FIXTURES / "task.json").read_text())
        self.receipt = json.loads((FIXTURES / "receipt-matching.json").read_text())

    def put(self, name, obj):
        p = self.root / name
        p.write_text(json.dumps(obj), encoding="utf-8")
        return p

    def run_case(self, *arguments, receipt_path=None):
        task = self.put("task.json", self.task)
        receipt = receipt_path if receipt_path is not None else self.put("receipt.json", self.receipt)
        before = (task.read_bytes(), receipt.read_bytes())
        response = subprocess.run(
            [sys.executable, str(ENTRY), str(task), str(receipt), *map(str, arguments)],
            capture_output=True, text=True, timeout=10, check=False,
        )
        out = json.loads(response.stdout)
        self.assertEqual(before, (task.read_bytes(), receipt.read_bytes()))
        return response.returncode, out

    def test_matching_is_not_outcome_verified(self):
        code, result = self.run_case()
        self.assertEqual((code, result["validation"]), (0, "MATCH"))
        self.assertFalse(result["task_outcome_verified"])
        self.assertEqual(result["duplicate_check"], "NOT_CHECKED")

    def test_stale_attempt_even_when_result_says_pass(self):
        code, result = self.run_case(receipt_path=FIXTURES / "receipt-stale.json")
        self.assertEqual((code, result["reason"]), (2, "mismatched attempt"))

    def test_wrong_revision(self):
        self.receipt["revision"] = "r02"
        self.assertEqual(self.run_case()[1]["reason"], "mismatched revision")

    def test_wrong_task(self):
        self.receipt["task_id"] = "TASK-DEMO-999"
        self.assertEqual(self.run_case()[1]["reason"], "mismatched task_id")

    def test_wrong_input(self):
        self.receipt["input_id"] = "OTHER-SYNTHETIC-INPUT"
        self.assertEqual(self.run_case()[1]["reason"], "mismatched input_id")

    def test_matching_failure_is_still_failure(self):
        self.receipt["status"] = "FAIL"
        code, result = self.run_case()
        self.assertEqual((code, result["validation"], result["receipt_status"]), (0, "MATCH", "FAIL"))

    def test_hash_checks_artifact_bytes_not_only_declaration(self):
        original = b"synthetic original bytes"
        path = self.root / "artifact.dat"
        path.write_bytes(original)
        digest = hashlib.sha256(original).hexdigest()
        self.task["artifact_sha256"] = self.receipt["artifact_sha256"] = digest
        code, result = self.run_case("--artifact", path)
        self.assertEqual((code, result["artifact_check"]), (0, "BYTES_MATCH"))
        self.assertEqual(self.run_case()[1]["artifact_check"], "DECLARATIONS_MATCH_BYTES_NOT_CHECKED")
        path.write_bytes(b"changed bytes")
        self.assertEqual(self.run_case("--artifact", path)[0], 2)

    def test_mismatched_declared_hash_is_rejected(self):
        self.task["artifact_sha256"] = "a" * 64
        self.receipt["artifact_sha256"] = "b" * 64
        self.assertEqual(self.run_case()[0], 2)

    def test_receipt_cannot_select_an_artifact_path(self):
        self.receipt["artifact_path"] = "any-file"
        self.assertEqual(self.run_case()[0], 2)

    def test_prior_receipt_replay_is_not_fresh(self):
        prior = self.put("prior.json", self.receipt)
        code, result = self.run_case("--seen", prior)
        self.assertEqual((code, result["validation"]), (3, "DUPLICATE"))

    def test_same_attempt_with_different_status_is_conflict(self):
        prior = self.put("prior.json", dict(self.receipt, status="FAIL"))
        self.assertEqual(self.run_case("--seen", prior)[0], 2)

    def test_malformed_and_duplicate_fields_are_rejected(self):
        p = self.root / "bad.json"
        for content in ('{"task_id":', '{"task_id":"a","task_id":"b"}'):
            p.write_text(content, encoding="utf-8")
            self.assertEqual(self.run_case(receipt_path=p)[0], 2)


if __name__ == "__main__":
    unittest.main()
