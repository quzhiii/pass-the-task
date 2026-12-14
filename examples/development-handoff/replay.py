"""Replay only the bundled fictional bookstore, never an existing checkout."""
import argparse
import hashlib
import os
from pathlib import Path
import shlex
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
TEST_SHA = "4809bcb879d38275c165f2ae4347b598cef150d82c87845e7bafa3fc226dd7af"
PINS = {
    "r01": {
        "base": "51d6788cb15d175fee1e8a816569f9b5704fd065",
        "tree": "a3739e8c3e028694bed653377d999f014cebacb1",
        "fix": "859bf2cc6225e768854df752a4c5f9915d23b5ad495f0c1d0c532824dcacd87d",
        "final": "536c67248f581664355d1ffb0f0428acc204b875",
    },
    "r02": {
        "base": "41fa97355cb6d718ae0827edadf611419afdda11",
        "tree": "7bd394960a9156c69f07d6d20e008429736bd104",
        "fix": "36e048ab2de8578c84fec7b254a69fd650864b357965f9dc2f6d0c4f49aa9fe4",
        "final": "ec251824a9b4467e148ffb736db3d39bd61edc87",
    },
}


def require(ok, reason):
    if not ok:
        raise SystemExit("STOP: " + reason)


class Sandbox:
    def __init__(self, folder, verbose):
        self.repo = Path(folder).resolve() / "repo"
        self.repo.mkdir()
        self.verbose = verbose
        # In particular, never inherit GIT_DIR, GIT_WORK_TREE or GIT_INDEX_FILE.
        self.env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
        self.env.pop("FORCE_COLOR", None)
        self.env.update(
            HOME=str(self.repo.parent), XDG_CONFIG_HOME=str(self.repo.parent),
            GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_ATTR_NOSYSTEM="1",
            LC_ALL="C", NO_COLOR="1",
            GIT_AUTHOR_NAME="Pass the Task Demo", GIT_COMMITTER_NAME="Pass the Task Demo",
            GIT_AUTHOR_EMAIL="demo@example.invalid", GIT_COMMITTER_EMAIL="demo@example.invalid",
        )

    def run(self, *args, expect=0):
        # Static argument lists only. No shell, and no commands read from cards or logs.
        label = shlex.join(args)
        exe = sys.executable if args[0] == "python" else args[0]
        proc = subprocess.run(
            [exe, *args[1:]], cwd=self.repo, env=self.env, stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace",
        )
        out = proc.stdout.rstrip()
        if self.verbose or proc.returncode != expect:
            print("$", label)
            if out:
                print(out.replace(str(self.repo), "<repo>"))
            print("exit =", proc.returncode)
        require(proc.returncode == expect, label + " unexpected exit")
        return out

    def seed(self, rev):
        self.run("git", "init", "-q", "--object-format=sha1", "--initial-branch=main", "--template=")
        self.run("git", "config", "core.autocrlf", "false")
        self.run("git", "config", "core.filemode", "false")
        for day, src, message in (
            (1, "bookstore.py.txt", "Seed bookstore promotion"),
            (2, "bookstore-r02.py.txt", "Extract the minimum book count"),
        ):
            (self.repo / "bookstore.py").write_bytes((HERE / "seed" / src).read_bytes())
            targets = ["bookstore.py"]
            if day == 1:
                tests = (HERE / "seed" / "test_bookstore.py.txt").read_bytes()
                (self.repo / "test_bookstore.py").write_bytes(tests)
                targets.append("test_bookstore.py")
            stamp = "2001-01-0%dT00:00:00+0000" % day
            self.env.update(GIT_AUTHOR_DATE=stamp, GIT_COMMITTER_DATE=stamp)
            if self.verbose:
                print("author/committer date:", stamp)
            self.run("git", "add", "--chmod=-x", "--", *targets)
            self.run("git", "commit", "-qm", message)
            if rev == "r01":
                break
        head = self.run("git", "rev-parse", "HEAD")
        tree = self.run("git", "rev-parse", "HEAD^{tree}")
        require(head == PINS[rev]["base"] and tree == PINS[rev]["tree"],
                "seed differs; check the raw LF files, dates and Git version")
        require(not self.run("git", "status", "--porcelain"), "dirty seed")
        return head

    def patch(self, rev, name, expected):
        directory = HERE if rev == "r01" else HERE / "r02"
        data = (directory / name).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        require(digest == expected, name + " SHA-256 mismatch")
        if self.verbose:
            print(name, len(data), "bytes; SHA-256:", digest)
        (self.repo.parent / name).write_bytes(data)
        return "../" + name

    def tests(self, phase):
        modules = ["test_bookstore"]
        total = 2
        if phase == "DRAFT":
            modules.append("test_boundary.BoundaryTests.test_three_books")
            total = 3
        elif phase in ("RED", "GREEN", "CHALLENGE"):
            modules.append("test_boundary")
            total = 4
        failure = {
            "RED": ("test_three_books", "BOOKMARK_AT_THREE", 3),
            "CHALLENGE": ("test_five_books", "BOOKMARK_ABOVE_THRESHOLD", 5),
        }.get(phase)
        code = 1 if failure else 0
        out = self.run("python", "-E", "-S", "-B", "-m", "unittest", "-v", *modules, expect=code)
        require("Ran %d tests in " % total in out, "unexpected test count")
        if failure:
            name, marker, books = failure
            require("FAIL: %s (test_boundary.BoundaryTests" % name in out
                    and "AssertionError: False is not True : " + marker in out
                    and out.endswith("FAILED (failures=1)"), "not the intended assertion")
            print("  %s: 3 passed, 1 failed at exactly %d books (exit 1)" % (phase, books))
        else:
            require(out.endswith("\nOK"), "not a clean pass")
            print("  %s: %d/%d passed (exit 0)" % (phase, total, total))


def replay(request, actual, verbose, red_only=False):
    with TemporaryDirectory(prefix="bookstore-") as tmp:
        box = Sandbox(tmp, verbose)
        head = box.seed(actual)
        pin = PINS[request]
        if head != pin["base"]:
            print("STOP_BASE_MISMATCH:", request, "requires", pin["base"], "found", head)
            require((request, actual) == ("r01", "r02"), "wrong base")
            # Separate lab diagnostic only: --check never applies the stale patch.
            old = box.patch("r01", "fix.patch", PINS["r01"]["fix"])
            error = box.run("git", "apply", "--check", "--index", old, expect=1)
            require("bookstore.py: patch does not apply" in error, "unexpected conflict")
            require(not box.run("git", "status", "--porcelain"), "conflict changed checkout")
            print("  Dry-run rejected stale fix (exit 1); no patch applied. New approval needed.")
            return

        print(request + "/a01", "base:", head)
        box.tests("LEGACY")
        test = box.patch(request, "regression.patch", TEST_SHA)
        if not red_only:
            fix = box.patch(request, "fix.patch", pin["fix"])
            box.run("git", "apply", "--check", "--index", test, fix)
        box.run("git", "apply", "--check", "--index", test)
        box.run("git", "apply", "--index", test)
        box.tests("RED")
        if red_only:
            print("  Expected failure reproduced without reading fix.patch.")
            return
        box.run("git", "apply", "--check", "--index", fix)
        box.run("git", "apply", "--index", fix)
        box.tests("GREEN")
        box.tests("REGRESSION")
        box.run("git", "diff", "--cached", "--check")
        box.run("git", "diff", "--exit-code")
        require(not box.run("git", "ls-files", "--others"), "unexpected files")
        require(box.run("git", "write-tree") == pin["final"], "wrong final tree")
        print("  Verified staged tree:", pin["final"])


def challenge(verbose):
    """The same intentionally wrong implementation faces both sets of tests."""
    with TemporaryDirectory(prefix="bookstore-") as tmp:
        box = Sandbox(tmp, verbose)
        box.seed("r01")
        test = box.patch("r01", "regression.patch", TEST_SHA)
        box.run("git", "apply", "--check", "--index", test)
        box.run("git", "apply", "--index", test)
        source = box.repo / "bookstore.py"
        bad = source.read_bytes().replace(b"book_count > 3", b"3 <= book_count <= 4")
        source.write_bytes(bad)
        print("Counterexample only: return 3 <= book_count <= 4")
        if verbose:
            box.run("git", "diff", "--", "bookstore.py")
        box.tests("DRAFT")
        box.tests("CHALLENGE")
        print("  Adding the 5-book check exposed the false pass.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--red-only", action="store_true", help="r01 without the product patch")
    modes.add_argument("--resolve-demo", action="store_true", help="simulate separate approval of r02")
    modes.add_argument("--challenge", action="store_true", help="expose a false pass at five books")
    parser.add_argument("--verbose", action="store_true", help="print commands, output and exits")
    args = parser.parse_args()
    if args.challenge:
        challenge(args.verbose)
    elif args.resolve_demo:
        print("Simulated approval only: r02, regenerated patch, fresh sandbox.")
        replay("r02", "r02", args.verbose)
    else:
        replay("r01", "r01", args.verbose, args.red_only)
        if not args.red_only:
            replay("r01", "r02", args.verbose)
            print("PASS: r01 verified and stale application refused. r02 repair not run.")


if __name__ == "__main__":
    try:
        main()
    except OSError as exc:
        raise SystemExit("STOP: " + str(exc))
