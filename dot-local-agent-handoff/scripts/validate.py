#!/usr/bin/env python3
"""Validate a local handoff envelope. This does not execute or approve a task."""

import argparse
import hashlib
import json
from pathlib import Path
import re


IDENTITY = ("task_id", "revision", "attempt", "input_id")
FIELDS = ("schema_version",) + IDENTITY
STATUSES = ("PASS", "FAIL", "BLOCKED", "NOT_RUN")
HASH_FIELD = "artifact_sha256"
MAX_ENVELOPE_BYTES = 64 * 1024


class Invalid(ValueError):
    """A record did not satisfy the published contract."""


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Invalid("duplicate JSON field")
        result[key] = value
    return result


def has_pattern(value, pattern):
    return isinstance(value, str) and re.fullmatch(pattern, value) is not None


def read_record(path, label, receipt=False):
    try:
        if not path.is_file():
            raise Invalid("expected a local regular file")
        with path.open("rb") as handle:
            data = handle.read(MAX_ENVELOPE_BYTES + 1)
        if len(data) > MAX_ENVELOPE_BYTES:
            raise Invalid("record exceeds 64 KiB")
        obj = json.loads(data.decode("utf-8"), object_pairs_hook=unique_object)
        required = FIELDS + (("status",) if receipt else ())
        if not isinstance(obj, dict) or not set(required) <= obj.keys():
            raise Invalid("missing fields or not a JSON object")
        if obj.keys() - (set(required) | {HASH_FIELD}):
            raise Invalid("unexpected field")
        if obj["schema_version"] != "1":
            raise Invalid("schema_version must be the string 1")
        if not has_pattern(obj["task_id"], r"TASK-[A-Z0-9]+(?:-[A-Z0-9]+)*") or len(obj["task_id"]) > 80:
            raise Invalid("invalid task_id")
        for key, pattern in (("revision", r"r[0-9]{2,}"), ("attempt", r"a[0-9]{2,}")):
            if not has_pattern(obj[key], pattern) or len(obj[key]) > 10:
                raise Invalid("invalid " + key)
        if not has_pattern(obj["input_id"], r"[A-Za-z0-9][A-Za-z0-9_.:@/+\-]{0,159}"):
            raise Invalid("invalid input_id")
        if HASH_FIELD in obj and not has_pattern(obj[HASH_FIELD], r"[a-f0-9]{64}"):
            raise Invalid("invalid artifact_sha256")
        if receipt and obj["status"] not in STATUSES:
            raise Invalid("invalid status")
        return obj
    except Invalid as exc:
        raise Invalid(label + ": " + str(exc)) from None
    except (ValueError, UnicodeError, RecursionError):
        raise Invalid(label + ": invalid UTF-8 JSON") from None
    except OSError:
        raise Invalid(label + ": unreadable file") from None


def hash_file(path):
    try:
        if not path.is_file():
            raise Invalid("artifact: expected a local regular file")
        h = hashlib.sha256()
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(64 * 1024), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        raise Invalid("artifact: unreadable file") from None


def check(task, receipt, artifact=None, previous=()):
    different = [field for field in IDENTITY if task[field] != receipt[field]]
    if different:
        raise Invalid("mismatched " + ", ".join(different))
    expected = task.get(HASH_FIELD)
    if expected is None and (HASH_FIELD in receipt or artifact is not None):
        raise Invalid("artifact hash is not pinned in the task")
    if expected is not None and receipt.get(HASH_FIELD) != expected:
        raise Invalid("mismatched or missing receipt artifact_sha256")
    if artifact is not None and hash_file(artifact) != expected:
        raise Invalid("artifact bytes do not match the pinned SHA-256")

    def attempt_key(record):
        return tuple(record[k] for k in ("task_id", "revision", "attempt"))

    same_attempt = [seen for seen in previous if attempt_key(seen) == attempt_key(receipt)]
    if any(seen != receipt for seen in same_attempt):
        raise Invalid("conflicting receipt for the same task, revision, and attempt")
    return {
        "validation": "DUPLICATE" if same_attempt else "MATCH",
        "receipt_status": receipt["status"],
        "artifact_check": "BYTES_MATCH" if artifact is not None else
                          "DECLARATIONS_MATCH_BYTES_NOT_CHECKED" if expected else "NOT_REQUESTED",
        "duplicate_check": "DUPLICATE" if same_attempt else
                           "NO_MATCH_IN_SUPPLIED_RECORDS" if previous else "NOT_CHECKED",
        "task_outcome_verified": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--artifact", type=Path, help="Check SHA-256 of this explicit local file")
    parser.add_argument("--seen", type=Path, action="append", default=[],
                        help="Compare with this prior local receipt; may be repeated")
    args = parser.parse_args()
    try:
        task = read_record(args.task, "task")
        receipt = read_record(args.receipt, "receipt", receipt=True)
        previous = [read_record(path, "prior receipt", receipt=True) for path in args.seen]
        result = check(task, receipt, args.artifact, previous)
    except Invalid as exc:
        print(json.dumps({"validation": "REJECTED", "reason": str(exc)}))
        return 2
    print(json.dumps(result))
    return 3 if result["validation"] == "DUPLICATE" else 0


if __name__ == "__main__":
    raise SystemExit(main())
