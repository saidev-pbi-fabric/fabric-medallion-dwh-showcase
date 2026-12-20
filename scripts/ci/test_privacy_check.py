# Exercises the privacy checker in disposable Git repositories.
# Requires Python 3 and Git on PATH.
# Run: python3 scripts/ci/test_privacy_check.py
# Prints a unittest summary and exits with 0 if all cases pass.

import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
from tempfile import gettempdir
import unittest
from uuid import uuid4


CHECKER = Path(__file__).resolve().with_name("privacy_check.py")
ALLOWED_EMAIL = "12345+saidev-pbi-fabric@users.noreply.github.com"
BLOCKED_WORD = "acmecorp"


def remove_read_only_file(operation, path, error):
    if not isinstance(error, PermissionError):
        raise error
    # Git marks loose objects read-only on Windows.
    os.chmod(path, stat.S_IWRITE)
    operation(path)


class PrivacyCheckTest(unittest.TestCase):
    def setUp(self):
        # Inherit the temp folder's permissions so sandboxed Git can access it on Windows.
        self.repo = Path(gettempdir()) / f"privacy-check-{uuid4().hex}"
        self.repo.mkdir()
        self.addCleanup(shutil.rmtree, self.repo, onexc=remove_read_only_file)
        self.git_env = {
            key: value for key, value in os.environ.items()
            if not key.startswith("GIT_")
        }
        self.git_env.update(
            GIT_CONFIG_GLOBAL=os.devnull,
            GIT_CONFIG_NOSYSTEM="1",
            GIT_AUTHOR_NAME="Test Author",
            GIT_AUTHOR_EMAIL=ALLOWED_EMAIL,
            GIT_COMMITTER_NAME="Test Committer",
            GIT_COMMITTER_EMAIL=ALLOWED_EMAIL,
        )
        self.git("init", "--quiet")
        self.base = self.commit("Initial commit")

    def git(self, *args, **env):
        result = subprocess.run(
            ("git", *args), cwd=self.repo, env={**self.git_env, **env},
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def commit(self, message="Update records", **env):
        self.git("add", "--all")
        self.git("commit", "--quiet", "--allow-empty", "-m", message, **env)
        return self.git("rev-parse", "HEAD")

    def run_check(self, *, blocked_words=BLOCKED_WORD, revision=None):
        env = self.git_env.copy()
        env.pop("BLOCKED_WORDS", None)
        if blocked_words is not None:
            env["BLOCKED_WORDS"] = blocked_words
        return subprocess.run(
            (sys.executable, str(CHECKER), revision or f"{self.base}..HEAD"),
            cwd=self.repo, env=env, capture_output=True, text=True,
        )

    def assert_pass(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout.strip(), "PRIVACY CHECK PASS")

    def assert_findings(self, result, *findings):
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            [*findings, f"PRIVACY CHECK FAIL: {len(findings)} findings"],
        )
        self.assertEqual(result.stderr, "")

    def test_clean_pass(self):
        (self.repo / "report.txt").write_text("Public data\n", encoding="utf-8")
        self.commit()
        self.assert_pass(self.run_check())

    def test_bad_author_email(self):
        self.commit(GIT_AUTHOR_EMAIL="author@example.test")
        self.assert_findings(
            self.run_check(),
            f"{self.git('rev-parse', '--short', 'HEAD')}: invalid author email author@example.test",
        )

    def test_bad_committer_email(self):
        self.commit(GIT_COMMITTER_EMAIL="committer@example.test")
        self.assert_findings(
            self.run_check(),
            f"{self.git('rev-parse', '--short', 'HEAD')}: invalid committer email committer@example.test",
        )

    def test_web_merge_committer_allowed(self):
        self.commit(GIT_COMMITTER_EMAIL="noreply@github.com")
        self.assert_pass(self.run_check())

    def test_blocked_word_in_added_line(self):
        path = self.repo / "public report.txt"
        path.write_text("Heading\nThird line\n", encoding="utf-8")
        self.base = self.commit()
        path.write_text("Heading\nACMECORP\nThird line\n", encoding="utf-8")
        self.commit()
        self.assert_findings(
            self.run_check(blocked_words="another, acmecorp "),
            "public report.txt:2: blocked word found",
        )

    def test_fabric_id_in_added_line(self):
        path = self.repo / "rayfin.yml"
        path.write_text("config:\n  itemId: <set at deploy>\n", encoding="utf-8")
        self.base = self.commit()
        path.write_text(f"config:\n  itemId: {'11111111'}-2222-3333-4444-555555555555\n", encoding="utf-8")
        self.commit()
        self.assert_findings(
            self.run_check(blocked_words="acmecorp"),
            "rayfin.yml:2: Fabric workspace, item or tenant id found",
        )

    def test_blocked_word_in_earlier_commit_message(self):
        self.commit("Update records\n\nReviewed by ACMECORP.")
        sha = self.git("rev-parse", "--short", "HEAD")
        self.commit()
        self.assert_findings(self.run_check(), f"{sha}: blocked word found")

    def test_missing_or_empty_blocked_words(self):
        self.commit()
        for blocked_words in (None, "", " , "):
            with self.subTest(blocked_words=blocked_words):
                self.assert_findings(
                    self.run_check(blocked_words=blocked_words),
                    "BLOCKED_WORDS secret is not set",
                )

    def test_blocked_word_never_appears_in_output(self):
        (self.repo / "acmecorp.txt").write_text("ACMECORP\n", encoding="utf-8")
        self.commit("Contact AcmeCorp", GIT_AUTHOR_EMAIL="acmecorp@example.test")
        result = self.run_check()
        sha = self.git("rev-parse", "--short", "HEAD")
        self.assert_findings(
            result,
            f"{sha}: invalid author email [redacted]",
            f"{sha}: blocked word found",
            "[redacted]:1: blocked word found",
        )
        self.assertNotIn(BLOCKED_WORD, (result.stdout + result.stderr).casefold())

    def test_removed_lines_and_binary_files_are_skipped(self):
        path = self.repo / "report.txt"
        path.write_text("acmecorp\n", encoding="utf-8")
        self.base = self.commit()
        path.write_text("Public data\n", encoding="utf-8")
        (self.repo / "report.bin").write_bytes(b"\0acmecorp\n")
        self.commit()
        self.assert_pass(self.run_check())

    def test_single_commit_uses_parent_and_ignores_earlier_messages(self):
        self.commit("Initial acmecorp import")
        root = self.git("rev-list", "--max-parents=0", "HEAD")
        (self.repo / "report.txt").write_text("Public data\n", encoding="utf-8")
        head = self.commit()
        self.assert_pass(self.run_check(revision=head))
        self.assert_pass(self.run_check(revision=root))
        (self.repo / "report.txt").write_text("Public data\nACMECORP\n", encoding="utf-8")
        head = self.commit()
        self.assert_findings(self.run_check(revision=head), "report.txt:2: blocked word found")


if __name__ == "__main__":
    unittest.main()
