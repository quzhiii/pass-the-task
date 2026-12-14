#!/usr/bin/env python3
"""Compare dev-1 sidecars and explicitly supplied local bytes. Never run recorded commands."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re


IDENTITY = ("task_id", "revision", "attempt", "input_id")
COUNTS = ("passed", "failed", "errors", "skipped")
STATES = ("PASS", "FAIL", "BLOCKED", "NOT_RUN")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def exact(obj, fields):
    require(isinstance(obj, dict) and obj.keys() == set(fields.split()), "missing or extra field")


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON field")
    return obj


def read(path):
    require(not path.is_symlink() and path.is_file(), "expected a non-symlink local file")
    with path.open("rb") as f:
        raw = f.read(65537)
    require(len(raw) <= 65536, "sidecar exceeds 64 KiB")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique), sha256(raw).hexdigest()


def text(s):
    return bool(isinstance(s, str) and s.strip() and "\x00" not in s and s.encode("utf-8"))


def oid(value, width=64):
    return isinstance(value, str) and len(value) == width and re.fullmatch("[0-9a-f]+", value) is not None


def git_oid(value, width):
    return oid(value, width) and value != "0" * width


def check_records(task, result, digest):
    keys = "schema_version task_id revision attempt input_id "
    exact(task, keys + "repository base_commit base_tree dependencies")
    exact(result, keys + "task_sha256 status patches tested_ref final_tree environment "
                         "applicability runs independent_review")
    require(task["schema_version"] == result["schema_version"] == "dev-1", "expected dev-1")
    for key, pattern, limit in zip(IDENTITY, (r"TASK-[A-Z0-9]+(?:-[A-Z0-9]+)*", r"r[0-9]{2,}",
                                             r"a[0-9]{2,}", r"[A-Za-z0-9][A-Za-z0-9_.:@/+\-]*"),
                                   (80, 10, 10, 160)):
        value = task[key]
        require(text(value) and len(value) <= limit and re.fullmatch(pattern, value)
                and value == result[key], "invalid or mismatched " + key)
    require(result["task_sha256"] == digest, "task bytes changed")
    base = task["base_commit"]
    require(text(task["repository"]) and (git_oid(base, 40) or git_oid(base, 64)), "invalid repository or base")
    for value in (task["base_tree"], result["tested_ref"], result["final_tree"]):
        require(value is None or git_oid(value, len(base)), "invalid Git object ID")
    require(result["status"] in STATES and text(result["environment"]), "invalid status or environment")


def manifests(task, result):
    paths = set()
    for entries, kind, choices in (
        (task["dependencies"], "required_state", ("in_base", "apply_in_order")),
        (result["patches"], "role", ("test", "product", "combined")),
    ):
        require(isinstance(entries, list), "expected an ordered array")
        for item in entries:
            exact(item, "path bytes sha256 " + kind)
            path = item["path"]
            require(text(path) and not re.search(r"[\\:\x00-\x1f]", path)
                    and not {"", ".", ".."}.intersection(path.split("/")) and path.casefold() not in paths,
                    "expected a unique relative artifact label")
            paths.add(path.casefold())
            require(type(item["bytes"]) is int and item["bytes"] > 0 and oid(item["sha256"])
                    and item[kind] in choices, "invalid artifact metadata")


def applicability(task, result):
    check = result["applicability"]
    needs_tree = any(x["required_state"] == "apply_in_order" for x in task["dependencies"])
    fields = "status base_commit command exit_code"
    if isinstance(check, dict) and check.get("status") == "not_checked":
        exact(check, fields)
        require(all(check[k] is None for k in ("base_commit", "command", "exit_code")),
                "no applicability observations expected")
        return
    exact(check, fields + (" effective_tree" if needs_tree else ""))
    require(result["patches"] and check["base_commit"] == task["base_commit"]
            and text(check["command"]), "missing patches, wrong base or no applicability command")
    if needs_tree:
        require(git_oid(check["effective_tree"], len(task["base_commit"])), "missing dependency tree")
    code = check["exit_code"]
    require(type(code) is int and ((check["status"] == "clean" and code == 0)
            or (check["status"] == "conflict" and code > 0)), "inconsistent applicability")
    if check["status"] == "conflict":
        require(result["status"] == "BLOCKED", "conflict must stop this attempt")


def runs(result):
    rows = result["runs"]
    require(isinstance(rows, list), "runs must be an array")
    phases = {"red": "FAIL", "green": "PASS", "regression": "PASS"}
    seen = set()
    distinct = set()
    for row in rows:
        exact(row, "phase status command exit_code passed failed errors skipped note")
        phase, status, code = row["phase"], row["status"], row["exit_code"]
        require(text(phase) and phase in phases and status in STATES and text(row["note"]),
                "invalid check or missing note")
        signature = json.dumps(row, sort_keys=True)
        require(signature not in distinct, "duplicate test row")
        distinct.add(signature)
        seen.add(phase)
        counts = [row[k] for k in COUNTS]
        absent = all(n is None for n in counts)
        counted = all(type(n) is int and n >= 0 for n in counts)
        require(row["command"] is None or text(row["command"]), "invalid command")
        if status == "NOT_RUN":
            require(code is None and absent, "unrun counts and exit must be null")
        elif status == "BLOCKED":
            require((code is None and absent) or (type(code) is int and text(row["command"])
                    and (absent or counted)), "invalid blocked observations")
        else:
            require(type(code) is int and counted and text(row["command"]), "missing test evidence")
            if status == "PASS":
                require(code == row["failed"] == row["errors"] == 0 and row["passed"] > 0,
                        "not a passing run")
            else:
                require(code > 0 and row["failed"] > 0 and row["errors"] == 0,
                        "assertion failure required; use BLOCKED for setup errors")
        if result["applicability"]["status"] == "conflict" and phase != "red":
            require(status in ("NOT_RUN", "BLOCKED"), "cannot claim a run on a conflicting candidate")
        if result["status"] == "PASS":
            require(status == phases[phase], "unexpected test outcome for a passing repair")
        if result["status"] == "NOT_RUN":
            require(status == "NOT_RUN", "NOT_RUN cannot include observed runs")
    require(seen == phases.keys(), "record red, green and regression separately")
    if result["status"] == "PASS":
        red = {row["command"] for row in rows if row["phase"] == "red"}
        green = {row["command"] for row in rows if row["phase"] == "green"}
        require(red <= green, "repeat each red check on the candidate")
        require(result["applicability"]["status"] == "clean" and result["tested_ref"]
                and result["final_tree"] and result["environment"].strip().upper() != "UNKNOWN"
                and any(x["role"] != "test" for x in result["patches"]), "incomplete repair evidence")
    if result["status"] == "NOT_RUN":
        require(result["applicability"]["status"] == "not_checked", "unexpected application check")


def review(result):
    item = result["independent_review"]
    exact(item, "status source version sha256")
    if item["status"] in ("NOT_RUN", "UNKNOWN"):
        require(all(item[x] is None for x in ("source", "version", "sha256")), "unverified review")
    else:
        require(item["status"] in ("PASS", "FAIL", "BLOCKED") and text(item["source"])
                and text(item["version"]) and oid(item["sha256"]), "incomplete review evidence")
        if item["status"] == "PASS":
            require(item["version"] == result["final_tree"], "review covered another tree")


def compare(items, paths):
    if not paths:
        return "NOT_CHECKED" if items else "NONE_DECLARED"
    require(len(paths) == len(items), "supply all artifacts of this type in declared order")
    for item, path in zip(items, paths):
        require(not path.is_symlink() and path.is_file(), "expected a non-symlink local file")
        limit = item.get("bytes")
        require(limit is None or path.stat().st_size == limit, "artifact byte count mismatch")
        h, size = sha256(), 0
        with path.open("rb") as f:
            while True:
                chunk = f.read(65536 if limit is None else min(65536, limit - size + 1))
                if not chunk:
                    break
                size += len(chunk)
                require(limit is None or size <= limit, "artifact exceeds declared bytes")
                h.update(chunk)
        require(h.hexdigest() == item["sha256"] and size == item.get("bytes", size),
                "artifact digest, byte count or order mismatch")
    return "BYTES_MATCH"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", type=Path)
    parser.add_argument("result", type=Path)
    parser.add_argument("--dependency", type=Path, action="append", default=[])
    parser.add_argument("--patch", type=Path, action="append", default=[])
    parser.add_argument("--review", type=Path)
    args = parser.parse_args()
    try:
        task, digest = read(args.task)
        result, result_digest = read(args.result)
        check_records(task, result, digest)
        manifests(task, result)
        applicability(task, result)
        runs(result)
        review(result)
        independent = result["independent_review"]
        report = dict(validation="MATCH", receipt_status=result["status"],
                      result_sha256=result_digest, applicability_reported=result["applicability"]["status"],
                      dependency_check=compare(task["dependencies"], args.dependency),
                      patch_check=compare(result["patches"], args.patch),
                      review_reported=independent["status"],
                      review_check=compare([independent] if independent["sha256"] else [],
                                           [args.review] if args.review else []),
                      task_outcome_verified=False)
    except (OSError, UnicodeError, RecursionError, json.JSONDecodeError):
        print(json.dumps(dict(validation="REJECTED", reason="unreadable file or invalid UTF-8 JSON")))
        return 2
    except ValueError as exc:
        print(json.dumps(dict(validation="REJECTED", reason=str(exc))))
        return 2
    print(json.dumps(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
