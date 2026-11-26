"""Tests of code-repo/tools/release.py, the release action: a real git (temporary repository and bare "origin"), a
simulated API, no network access.

Run from the repository root:
    python3 -B -m unittest discover -s en/templates/tests -t .
"""
import contextlib
import hashlib
import io
import json
import shutil
import subprocess
import tempfile
import unittest
import urllib.request
from pathlib import Path

from .test_tools import TEMPLATES, load

SCRIPT = TEMPLATES / "code-repo" / "tools" / "release.py"
WORKFLOW = TEMPLATES / "code-repo" / ".github" / "workflows" / "release.yml"
REPO = "owner/tool"
TOKEN = "ghs_SECRETTOKEN0123456789"
TAG = "X-V1.7.0"
TITLE = f"{TAG} — 16 November 2026"
NUMBERS = "Each version is a GitHub release, tagged `X-V<major>.<minor>.<patch>`.\n\n- **Major**: a redesign."
CHANGELOG = (f"# Changelog\n\nWhat changes.\n\n### Version numbers\n\n{NUMBERS}\n\n## Unreleased\n\n"
             f"## {TAG} — 16 November 2026\n\n- x\n")
NOTES = f"The text of the release\n\n## Version numbers\n\n{NUMBERS}\n"
DATA = b"PK\x03\x04 some bytes"


def git(cwd, *args):
    p = subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=str(cwd),
                       capture_output=True, text=True, encoding="utf-8")
    assert p.returncode == 0, p.stderr
    return p.stdout.strip()


class FakeApi:
    def __init__(self):
        self.calls, self.bodies, self.releases, self.tags, self.files = [], [], {}, {}, {}
        self.fail, self.next_id = {}, 100  # fail: (method, part of the path) -> (status, object)

    @property
    def writes(self):
        return [c for c in self.calls if c[0] != "GET"]

    def request(self, method, path, body=None, file=None):
        self.calls.append((method, path))
        for (m, part), answer in self.fail.items():
            if m == method and part in path:
                return answer
        base = f"/repos/{REPO}"
        if method == "GET" and path.startswith(f"{base}/git/ref/tags/"):
            t = path.rsplit("/", 1)[1]
            return (200, {"object": {"type": "commit", "sha": self.tags[t]}}) if t in self.tags else (404, None)
        if method == "GET" and path.startswith(f"{base}/releases?"):
            return 200, [dict(r) for r in self.releases.values()]
        if method == "POST" and path == f"{base}/releases":
            self.bodies.append(body)
            self.next_id += 1
            self.releases[self.next_id] = dict(body, id=self.next_id,
                                               upload_url=f"https://uploads.github.com{base}/releases/{self.next_id}/assets{{?name}}")
            self.files[self.next_id] = []
            return 201, self.releases[self.next_id]
        if method == "POST" and path.startswith("https://uploads.github.com/"):
            rid = int(path.split("/releases/")[1].split("/")[0])
            self.files[rid].append({"name": path.split("name=")[1], "size": Path(file).stat().st_size})
            return 201, {}
        if method == "GET" and "/assets" in path:
            return 200, self.files[int(path.split("/releases/")[1].split("/")[0])]
        if method == "PATCH":
            r = self.releases[int(path.rsplit("/", 1)[1])]
            r.update(body)
            self.tags[r["tag_name"]] = r["target_commitish"]
            return 200, r
        if method == "GET" and path.startswith(f"{base}/releases/tags/"):
            t = path.rsplit("/", 1)[1]
            return next(((200, r) for r in self.releases.values() if r["tag_name"] == t and not r["draft"]), (404, None))
        if method == "GET" and path.startswith(f"{base}/releases/") and path.rsplit("/", 1)[1].isdigit():
            r = self.releases.get(int(path.rsplit("/", 1)[1]))
            return (200, dict(r)) if r else (404, None)
        if method == "DELETE":
            del self.releases[int(path.rsplit("/", 1)[1])]
            return 204, None
        raise AssertionError(f"unexpected call {method} {path}")


class ReleaseCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = load(SCRIPT, "release_for_tests")

    def setUp(self):
        self.folder = Path(tempfile.mkdtemp(prefix="release-"))
        self.addCleanup(shutil.rmtree, self.folder, True)
        real = urllib.request.urlopen

        def forbidden(*a, **k):
            raise AssertionError("network access in a test")
        urllib.request.urlopen = forbidden
        self.addCleanup(setattr, urllib.request, "urlopen", real)

    def build(self, branch=f"release/{TAG}", tag=TAG, changelog=CHANGELOG, notes=NOTES, files=None,
              manifest=True, edit=None, main_ahead=False, outside_release=False, extra=None):
        """A bare origin, a commit C on main, the release branch, then the action's clone on its head."""
        origin, w = self.folder / "origin.git", self.folder / "work"
        git(self.folder, "init", "-q", "--bare", "-b", "main", str(origin))
        git(self.folder, "clone", "-q", str(origin), str(w))
        git(w, "checkout", "-q", "-b", "main")
        (w / "CHANGELOG.md").write_text(changelog, encoding="utf-8")
        git(w, "add", "CHANGELOG.md")
        git(w, "commit", "-q", "-m", "C")
        c = git(w, "rev-parse", "HEAD")
        git(w, "push", "-q", "origin", "main")
        git(w, "checkout", "-q", "-b", branch)
        rel = w / ".release"
        (rel / "assets").mkdir(parents=True)
        (rel / "notes.md").write_text(notes, encoding="utf-8")
        listed = []
        for name, data in (files if files is not None else {"tool_a.zip": DATA, "tool_b.zip": DATA + b"2"}).items():
            (rel / "assets" / name).write_bytes(data)
            manifest_name = name.rsplit(".part", 1)[0] if ".part" in name else name
            if not any(x["name"] == manifest_name for x in listed):
                listed.append({"name": manifest_name, "size": 0, "sha256": ""})
        for x in listed:  # size and sha256 of the whole file (joined if it is in parts)
            parts = sorted(p for p in (rel / "assets").iterdir() if p.name.startswith(x["name"]))
            data = b"".join(p.read_bytes() for p in parts)
            x["size"], x["sha256"] = len(data), hashlib.sha256(data).hexdigest()
        if extra:
            (rel / "assets" / extra).write_bytes(b"x")
        m = {"tag": tag, "title": TITLE, "commit": c, "assets": listed}
        if edit:
            edit(m)
        if manifest:
            (rel / "manifest.json").write_text(json.dumps(m), encoding="utf-8")
        if outside_release:
            (w / "README.md").write_text("intruder", encoding="utf-8")
        git(w, "add", "-A")
        git(w, "commit", "-q", "-m", "release files")
        git(w, "push", "-q", "origin", branch)
        if main_ahead:
            git(w, "checkout", "-q", "main")
            (w / "CHANGELOG.md").write_text(changelog + "\nmore\n", encoding="utf-8")
            git(w, "commit", "-q", "-am", "later")
            git(w, "push", "-q", "origin", "main")
        action = self.folder / "action"
        git(self.folder, "clone", "-q", str(origin), str(action))
        git(action, "checkout", "-q", "--detach", f"origin/{branch}")
        self.api, self.origin, self.c, self.branch = FakeApi(), origin, c, branch
        self.deps = self.r.Deps(self.r.Git(action), self.api, REPO, TOKEN, now=lambda: 1795000000)

    def run_action(self):
        """Runs the action; its log goes to self.log, not to the screen."""
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            code = self.r.run(self.deps, self.branch)
        self.log = buffer.getvalue()
        return code

    def on_origin(self, path):
        p = subprocess.run(["git", "show", f"{self.branch}:{path}"], cwd=str(self.origin), capture_output=True,
                           text=True, encoding="utf-8")
        return p.stdout if p.returncode == 0 else None

    def branches(self):
        return git(self.origin, "branch", "--format=%(refname:short)").split()


class TestPublication(ReleaseCase):
    def test_successful_publication_in_order(self):
        self.build()
        self.assertEqual(self.run_action(), 0)
        base = f"/repos/{REPO}"
        up = f"https://uploads.github.com{base}/releases/101/assets?name="
        self.assertEqual(self.api.calls, [
            ("GET", f"{base}/git/ref/tags/{TAG}"), ("GET", f"{base}/releases?per_page=100&page=1"),
            ("POST", f"{base}/releases"), ("POST", up + "tool_a.zip"), ("POST", up + "tool_b.zip"),
            ("GET", f"{base}/releases/101/assets?per_page=100"), ("PATCH", f"{base}/releases/101"),
            ("GET", f"{base}/releases/tags/{TAG}"), ("GET", f"{base}/git/ref/tags/{TAG}")])
        self.assertEqual(self.api.bodies[0], {"tag_name": TAG, "target_commitish": self.c, "name": TITLE, "body": NOTES,
                                              "draft": True, "prerelease": False})
        self.assertEqual(self.api.tags[TAG], self.c)
        self.assertNotIn(self.branch, self.branches())

    def test_without_manifest_no_call(self):
        self.build(manifest=False)
        self.assertEqual(self.run_action(), 0)
        self.assertEqual(self.api.calls, [])
        self.assertIn(self.branch, self.branches())

    def test_a_file_in_three_parts_is_joined_then_uploaded(self):
        self.build(files={"big.zip.part001": b"aaa", "big.zip.part002": b"bbb", "big.zip.part003": b"c"})
        self.assertEqual(self.run_action(), 0)
        self.assertEqual(self.api.files[101], [{"name": "big.zip", "size": 7}])
        self.assertEqual(self.deps.joined, {}, "the joined files are deleted at the end")


class TestChecks(ReleaseCase):
    def test_each_failing_check_writes_nothing_and_pushes_failed(self):
        def other_tag(m):
            m["tag"] = "X-V1.8.0"

        def extra_key(m):
            m["other"] = 1

        cases = [("1", {"edit": other_tag}), ("1", {"edit": extra_key}), ("1", {"branch": "release/other"}),
                 ("2", {"outside_release": True}), ("2", {"main_ahead": True}),
                 ("3", {"changelog": "# Changelog\n\n### Version numbers\n\nx\n\n## Unreleased\n"}),
                 ("5", {"extra": "intruder.zip"}), ("5", {"files": {"bad name.zip": DATA}}),
                 ("6", {"notes": "  \n"}), ("7", {"notes": "The text, without the paragraph\n"}),
                 ("7", {"notes": NOTES.replace("redesign", "rewrite")})]
        for check, options in cases:
            with self.subTest(check=check, options=sorted(options)):
                shutil.rmtree(self.folder)
                self.folder.mkdir()
                self.build(**options)
                self.assertEqual(self.run_action(), 1)
                self.assertEqual(self.api.writes, [])
                failed = self.on_origin(".release/FAILED.md")
                self.assertIsNotNone(failed)
                self.assertIn(f"Check or step: {check}\n", failed)
                self.assertIn(self.branch, self.branches())

    def test_a_prefix_not_in_capital_letters_is_refused(self):
        self.build()
        before = self.r.PREFIX
        self.addCleanup(setattr, self.r, "PREFIX", before)
        self.r.PREFIX = "x2"
        self.assertEqual(self.run_action(), 1)
        self.assertEqual(self.api.writes, [])
        self.assertIn("capital letters only", self.on_origin(".release/FAILED.md"))

    def test_check_4_a_tag_or_a_draft_already_exists(self):
        self.build()
        self.api.tags[TAG] = "a" * 40
        self.assertEqual(self.run_action(), 1)
        self.assertEqual(self.api.writes, [])
        self.assertIn("Check or step: 4", self.on_origin(".release/FAILED.md"))

    def test_upload_failing_the_draft_is_deleted(self):
        self.build()
        self.api.fail[("POST", "tool_b.zip")] = (500, {"message": "outage"})
        self.assertEqual(self.run_action(), 1)
        self.assertEqual(self.api.releases, {})
        self.assertIn(("DELETE", f"/repos/{REPO}/releases/101"), self.api.calls)
        self.assertIn("The draft release was deleted.", self.on_origin(".release/FAILED.md"))


    def test_publication_timed_out_but_done_the_release_is_not_deleted(self):
        """The publish PATCH fails on the client side, but GitHub published: the read back sees it, nothing is deleted."""
        self.build()
        real = self.api.request

        def timed_out(method, path, body=None, file=None):
            if method == "PATCH":
                real(method, path, body=body, file=file)
                raise TimeoutError("timed out")
            return real(method, path, body=body, file=file)
        self.api.request = timed_out
        self.assertEqual(self.run_action(), 1)
        self.assertNotIn("DELETE", [c[0] for c in self.api.calls])
        self.assertIn(101, self.api.releases)
        self.assertFalse(self.api.releases[101]["draft"])
        self.assertIn("nothing is deleted", self.on_origin(".release/FAILED.md"))


class TestTrial(ReleaseCase):
    def test_a_trial_replays_the_checks_without_creating_anything(self):
        self.build(branch="release/trial-first", main_ahead=True)
        self.assertEqual(self.run_action(), 0)
        self.assertEqual(self.api.writes, [])
        checked = self.on_origin(".release/CHECK.md")
        self.assertEqual([line.split(" - ")[0] for line in checked.splitlines()], [f"{n}. OK" for n in range(1, 8)])
        self.assertIn("the head of main: no", checked)
        self.assertIn(self.branch, self.branches())


class TestToken(ReleaseCase):
    def test_the_token_is_never_written(self):
        self.build()
        self.api.fail[("GET", "/releases?")] = (500, {"message": f"refused for {TOKEN}"})
        self.assertEqual(self.run_action(), 1)
        self.assertIn("FAILED at 4", self.log)
        self.assertNotIn(TOKEN, self.log)
        self.assertNotIn(TOKEN, self.on_origin(".release/FAILED.md"))
        self.assertIn("***", self.on_origin(".release/FAILED.md"))


class TestWorkflow(unittest.TestCase):
    def test_the_workflow_asks_only_contents_write_and_runs_the_script(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("      - 'release/**'\n", text)
        self.assertIn("permissions:\n  contents: write\n\n", text)
        self.assertIn("run: python3 -B tools/release.py\n", text)
        self.assertIn("fetch-depth: 0", text)


if __name__ == "__main__":
    unittest.main()
