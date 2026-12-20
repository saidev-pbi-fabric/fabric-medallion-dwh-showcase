# Checks commit emails, commit messages, and added text for privacy violations.
# Requires Python 3, Git, and a comma-separated BLOCKED_WORDS environment variable.
# Run: python3 scripts/ci/privacy_check.py BASE..HEAD (or pass one commit SHA).
# Prints finding locations and a pass/fail summary, then exits with 0 or 1.

import ast
import os
import re
import subprocess
import sys


NOREPLY_EMAIL = re.compile(r"\d+\+saidev-pbi-fabric@users\.noreply\.github\.com")
FABRIC_ID = re.compile(
    r"(?:workspace|item|tenant)Id[\"']?\s*[:=]\s*[\"']?[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",
    re.IGNORECASE,
)
HUNK_HEADER = re.compile(rb"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")
PATCH_OPTIONS = (
    "--no-color", "--no-ext-diff", "--no-textconv", "--unified=0",
    "--src-prefix=a/", "--dst-prefix=b/",
)


def git(*args):
    return subprocess.run(
        ("git", "-c", "core.quotePath=true", *args), check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout


def patch_path(header):
    path = header.removesuffix(b"\t")
    if path.startswith(b'"'):
        # Git quotes unusual path bytes using C-style and octal escapes.
        path = ast.literal_eval("b" + path.decode("ascii"))
    return path.removeprefix(b"b/").decode("utf-8", errors="replace")


def added_lines(patch):
    path = None
    line_number = None
    for line in patch.split(b"\n"):
        if line.startswith(b"diff --git "):
            path = None
            line_number = None
        elif line_number is None and line.startswith(b"+++ "):
            path = patch_path(line[4:])
        elif hunk := HUNK_HEADER.match(line):
            line_number = int(hunk[1])
        elif path is not None and line_number is not None:
            if line.startswith(b"+"):
                yield path, line_number, line[1:].decode("utf-8", errors="replace")
            if line.startswith((b"+", b" ")):
                line_number += 1


def check(revision, blocked_words):
    def contains_blocked_word(value):
        folded = value.casefold()
        return any(word in folded for word in blocked_words)

    def log_value(value):
        if contains_blocked_word(value):
            return "[redacted]"
        return "".join(
            character if character.isprintable() else ascii(character)[1:-1]
            for character in value
        )

    base, separator, head = revision.partition("..")
    if separator:
        history = ()
        patch = git("diff", *PATCH_OPTIONS, "--end-of-options", base, head, "--")
    else:
        history = ("-1",)
        patch = git(
            "show", "--format=", "--root", "--diff-merges=first-parent",
            *PATCH_OPTIONS, "--end-of-options", revision, "--",
        )
    log = git(
        "log", *history, "-z", "--format=%h%x00%ae%x00%ce%x00%B",
        "--end-of-options", revision, "--",
    )

    fields = iter(log.decode("utf-8", errors="replace").split("\0")[:-1])
    for sha, author, committer, message in zip(fields, fields, fields, fields, strict=True):
        location = log_value(sha)
        if not NOREPLY_EMAIL.fullmatch(author):
            yield f"{location}: invalid author email {log_value(author)}"
        if committer != "noreply@github.com" and not NOREPLY_EMAIL.fullmatch(committer):
            yield f"{location}: invalid committer email {log_value(committer)}"
        if contains_blocked_word(message):
            yield f"{location}: blocked word found"

    for path, line_number, line in added_lines(patch):
        if contains_blocked_word(line):
            yield f"{log_value(path)}:{line_number}: blocked word found"
        if FABRIC_ID.search(line):
            yield f"{log_value(path)}:{line_number}: Fabric workspace, item or tenant id found"


def main():
    blocked_words = [
        word.strip().casefold()
        for word in os.environ.get("BLOCKED_WORDS", "").split(",")
        if word.strip()
    ]
    findings = 0
    if not blocked_words:
        print("BLOCKED_WORDS secret is not set")
        findings = 1
    elif len(sys.argv) != 2:
        print("Expected one commit range or commit SHA")
        findings = 1
    else:
        try:
            for finding in check(sys.argv[1], blocked_words):
                print(finding)
                findings += 1
        except (subprocess.CalledProcessError, OSError, ValueError, SyntaxError):
            print("Could not read Git history or diff")
            findings += 1

    if findings:
        print(f"PRIVACY CHECK FAIL: {findings} findings")
        return 1
    print("PRIVACY CHECK PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
