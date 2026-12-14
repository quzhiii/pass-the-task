"""Offline, invented records only: these tests never apply a patch or run a recorded command."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1] / "dot-local-agent-handoff"
ENTRY = SKILL / "scripts" / "validate_development.py"
TASK = SKILL / "assets" / "development-task.json"
RESULT = SKILL / "assets" / "development-result.json"


class DevelopmentCLI(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.task = json.loads(TASK.read_bytes())
        self.result = json.loads(RESULT.read_bytes())
        self.base = self.task["base_commit"]

    def invoke(self, task, result, *args):
        before = {p.name: p.read_bytes() for p in self.root.iterdir()}
        proc = subprocess.run([sys.executable, str(ENTRY), str(task), str(result), *map(str, args)],
                              cwd=self.root, capture_output=True, text=True, timeout=10, check=False)
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.root.iterdir()})
        self.assertEqual(proc.stderr, "")
        return proc.returncode, json.loads(proc.stdout)

    def run_case(self, *args, suffix=b""):
        task, result = self.root / "task.json", self.root / "result.json"
        raw = json.dumps(self.task).encode()
        task.write_bytes(raw + suffix)
        self.result["task_sha256"] = sha256(raw).hexdigest()
        result.write_text(json.dumps(self.result), encoding="utf-8")
        return self.invoke(task, result, *args)

    def fixture(self, name, data, **kwargs):
        path = self.root / name
        path.write_bytes(data)
        return path, dict(path="labels/" + name, bytes=len(data), sha256=sha256(data).hexdigest(), **kwargs)

    def repair(self):
        test, t = self.fixture("test.patch", b"test\n", role="test")
        fix, f = self.fixture("fix.patch", b"updated fix\n", role="product")
        self.result.update(status="PASS", patches=[t, f], tested_ref=self.base, final_tree="b" * 40,
                           environment="synthetic Python 3",
                           applicability=dict(status="clean", base_commit=self.base,
                                              command="git apply --check test.patch fix.patch", exit_code=0))
        for row in self.result["runs"]:
            red = row["phase"] == "red"
            row.update(status="FAIL" if red else "PASS", command="touch should-never-exist",
                       exit_code=int(red), passed=0 if red else 1, failed=int(red), errors=0,
                       skipped=0, note="Synthetic assertion: expected 4, got 3" if red else "Synthetic")
        return test, fix

    def test_shipped_templates_are_bound_not_run_records(self):
        code, out = self.invoke(TASK, RESULT)
        self.assertEqual((code, out["validation"], out["receipt_status"]), (0, "MATCH", "NOT_RUN"))
        self.assertFalse(out["task_outcome_verified"])

    def test_pass_is_only_a_declaration_unless_bytes_are_explicit(self):
        test, fix = self.repair()
        code, out = self.run_case()
        self.assertEqual((code, out["patch_check"], out["review_reported"]), (0, "NOT_CHECKED", "NOT_RUN"))
        code, out = self.run_case("--patch", test, "--patch", fix)
        self.assertEqual((code, out["patch_check"]), (0, "BYTES_MATCH"))
        self.assertFalse(out["task_outcome_verified"])
        self.assertEqual(out["result_sha256"], sha256((self.root / "result.json").read_bytes()).hexdigest())

    def test_patch_order_length_and_line_endings_are_significant(self):
        test, fix = self.repair()
        self.assertEqual(self.run_case("--patch", fix, "--patch", test)[0], 2)
        self.assertEqual(self.run_case("--patch", test)[0], 2)
        self.result["patches"][0]["bytes"] += 1
        self.assertEqual(self.run_case("--patch", test, "--patch", fix)[0], 2)
        self.result["patches"][0]["bytes"] -= 1
        fix.write_bytes(b"updated fix\r\n")
        self.assertEqual(self.run_case("--patch", test, "--patch", fix)[0], 2)

    def test_every_identity_field_and_exact_task_bytes_must_match(self):
        for key in ("task_id", "revision", "attempt", "input_id"):
            with self.subTest(key=key):
                self.result[key] += "9"
                self.assertEqual(self.run_case()[0], 2)
                self.result[key] = self.task[key]
        self.assertEqual(self.run_case(suffix=b"\n")[0], 2)

    def test_depends_on_a_distinct_effective_tree_and_ordered_bytes(self):
        self.repair()
        one, p = self.fixture("first.patch", b"one", required_state="in_base")
        two, q = self.fixture("second.patch", b"two", required_state="apply_in_order")
        self.task["dependencies"] = [p, q]
        self.assertEqual(self.run_case()[0], 2)
        self.result["applicability"]["effective_tree"] = "c" * 40
        code, out = self.run_case("--dependency", one, "--dependency", two)
        self.assertEqual((code, out["dependency_check"], out["patch_check"]), (0, "BYTES_MATCH", "NOT_CHECKED"))
        self.assertEqual(self.run_case("--dependency", two, "--dependency", one)[0], 2)
        q["required_state"] = "maybe"
        self.assertEqual(self.run_case()[0], 2)

    def test_conflict_is_a_matched_blocker_not_a_green_light(self):
        self.repair()
        self.result["applicability"].update(status="conflict", exit_code=1)
        self.assertEqual(self.run_case()[0], 2)
        self.result.update(status="BLOCKED", runs=json.loads(RESULT.read_bytes())["runs"],
                           tested_ref=None, final_tree=None)
        code, out = self.run_case()
        self.assertEqual((code, out["receipt_status"], out["applicability_reported"]), (0, "BLOCKED", "conflict"))
        self.result["applicability"]["base_commit"] = "d" * 40
        self.assertEqual(self.run_case()[0], 2)

    def test_setup_error_zero_discovery_and_skips_cannot_fake_a_pass(self):
        self.repair()
        for index, updates in [(0, {"errors": 1}), (0, {"failed": 0}), (0, {"exit_code": 0}),
                               (1, {"passed": 0, "skipped": 7}), (1, {"command": "another-suite"}),
                               (2, {"exit_code": True}),
                               (2, {"failed": 1}), (2, {"skipped": -1})]:
            with self.subTest(index=index, updates=updates):
                row = self.result["runs"][index]
                old = row.copy()
                row.update(updates)
                self.assertEqual(self.run_case()[0], 2)
                row.update(old)
        self.result["runs"].pop()
        self.assertEqual(self.run_case()[0], 2)

    def test_unknown_review_and_not_run_counts_are_not_invented(self):
        self.result["independent_review"]["status"] = "UNKNOWN"
        self.assertEqual(self.run_case()[0], 0)
        self.result["runs"][0]["skipped"] = 0
        self.assertEqual(self.run_case()[0], 2)

    def test_review_bytes_and_exact_reviewed_version(self):
        self.repair()
        receipt, evidence = self.fixture("review.md", b"synthetic reviewer receipt")
        self.result["independent_review"] = dict(status="PASS", source="review.md",
                                                 version=self.result["final_tree"], sha256=evidence["sha256"])
        code, out = self.run_case("--review", receipt)
        self.assertEqual((code, out["review_check"]), (0, "BYTES_MATCH"))
        self.result["independent_review"]["version"] = self.base
        self.assertEqual(self.run_case()[0], 2)
        self.result["independent_review"]["version"] = self.result["final_tree"]
        receipt.write_bytes(b"replacement")
        self.assertEqual(self.run_case("--review", receipt)[0], 2)

    def test_explicit_symlink_is_not_a_patch(self):
        test, fix = self.repair()
        link = self.root / "link.patch"
        try:
            link.symlink_to(fix)
        except (OSError, NotImplementedError):
            self.skipTest("local symlink creation unavailable")
        self.assertEqual(self.run_case("--patch", test, "--patch", link)[0], 2)

    def test_null_git_ids_and_exact_duplicate_runs(self):
        self.repair()
        self.result["runs"].append(self.result["runs"][0].copy())
        self.assertEqual(self.run_case()[0], 2)
        self.result["runs"].pop()
        self.result["final_tree"] = "0" * 40
        self.assertEqual(self.run_case()[0], 2)

    def test_invalid_paths_short_hashes_and_duplicate_keys(self):
        self.repair()
        for path in ("../x", "C:\\x", "/tmp/x", "a//b", "labels/test.patch", "labels/TEST.patch"):
            self.result["patches"][1]["path"] = path
            self.assertEqual(self.run_case()[0], 2)
        self.result["patches"][1]["path"] = "fix.patch"
        self.task["base_commit"] = self.result["applicability"]["base_commit"] = "aaaaaaa"
        self.assertEqual(self.run_case()[0], 2)
        dup = self.root / "duplicate.json"
        dup.write_bytes(RESULT.read_bytes().replace(b'{', b'{"status":"PASS",', 1))
        self.assertEqual(self.invoke(TASK, dup)[0], 2)


if __name__ == "__main__":
    unittest.main()
