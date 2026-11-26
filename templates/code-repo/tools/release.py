"""Publishes a GitHub release from a release/** branch — template of the PL method package (method §2, step 6), run by
the action .github/workflows/release.yml of the code repository. Standard library only.

    python3 tools/release.py      reads GITHUB_REPOSITORY, GITHUB_REF_NAME, GITHUB_TOKEN; exit code 0 if all is well, 1 otherwise

Why: a session can neither push a tag nor create a release (pushing a tag cuts off, the API answers 403); it can push
a branch. The PL pushes release/<TAG> on the owner's go line; this action checks, then sets the tag and the release,
with its files attached.

Branch release/<PREFIX>-V<x.y.z>: publication. Branch release/trial-<name>: the same checks, nothing is created.
The branch starts from a commit C (the head of main) and adds to it only files under .release/: notes.md (the text of
the release), assets/<name> (the attached files), manifest.json pushed last ({"tag", "title", "commit": C,
"assets": [{"name", "size", "sha256"}]}, exact keys). A file too big for a push arrives in parts <name>.part001,
.part002…: they are joined outside the repository, then the joined file is checked and uploaded.
Without .release/manifest.json on the branch: nothing is done.

The seven checks, in order; the first one failing stops everything: 1 the branch name and the manifest; 2 C is an
ancestor of the head, the branch changes nothing outside .release/, and, for a publication, C is the head of main;
3 the CHANGELOG of C has a title "## <tag> — "; 4 neither the tag nor a release (draft included) exists; 5 each file
has the size and the sha256 of the manifest, no other file; 6 notes.md is not empty; 7 notes.md ends with the
paragraph "## <VERSION_NUMBERS_TITLE>", word for word the block "### <VERSION_NUMBERS_TITLE>" of the CHANGELOG header
of C. The publication: a draft, the files uploaded and read back, the publication (which creates the tag on C), the
release read back, the branch deleted. A failure: the draft deleted if it still reads back as a draft (never a published release), .release/FAILED.md pushed to the branch, code 1.
A trial pushes .release/CHECK.md (one line per check). Git and the API go through the Deps object, which the tests
replace. The token is never written: every text that goes out (log, FAILED.md, CHECK.md) goes through Deps.scrub.
"""
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

# ── Values of this project: to adapt ──
PREFIX = os.environ.get("TAG_PREFIX", "X")         # the tag is <PREFIX>-V<x.y.z>, PREFIX in capital letters only (check 4
                                                   # of the checker reads only those); the action passes it
VERSION_NUMBERS_TITLE = "Version numbers"          # the title of the CHANGELOG header block that the notes repeat
RE_FILE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")  # the allowed names of the attached files
# ──────────────────────────────────────

DEFAULT_API = "https://api.github.com"
BOT_NAME = "github-actions[bot]"
BOT_MAIL = "41898283+github-actions[bot]@users.noreply.github.com"
MAX_SIZE = 2 * 1024 ** 3
FOLDER = ".release"
MANIFEST_KEYS = ("tag", "title", "commit", "assets")
FILE_KEYS = ("name", "size", "sha256")
RE_TRIAL_BRANCH = re.compile(r"release/trial-[A-Za-z0-9._-]+")
RE_COMMIT = re.compile(r"[0-9a-f]{40}")
RE_SHA = re.compile(r"[0-9a-f]{64}")


def re_tag():
    return re.compile(re.escape(PREFIX) + r"-V\d+\.\d+\.\d+")


class Failure(Exception):
    """A check or a step of the publication failed; `what` names it."""

    def __init__(self, what, message):
        super().__init__(message)
        self.what = what
        self.message = message


class Git:
    def __init__(self, cwd):
        self.cwd = str(cwd)

    def run(self, *args, check=True):
        p = subprocess.run(["git", *args], cwd=self.cwd, capture_output=True, text=True, encoding="utf-8",
                           errors="replace")
        if check and p.returncode != 0:
            raise RuntimeError(f"git {args[0]} failed: {(p.stderr or p.stdout).strip()}")
        return p


class Api:
    """The GitHub REST API. request(method, path_or_url, body=None, file=None) -> (status, JSON object or None)."""

    def __init__(self, token, base=DEFAULT_API):
        self.token = token
        self.base = base

    def request(self, method, path, body=None, file=None):
        url = path if path.startswith("https://") else self.base + path
        h = {"Authorization": f"Bearer {self.token}", "Accept": "application/vnd.github+json",
             "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "release-action"}
        data = None
        if body is not None:
            data = json.dumps(body).encode("utf-8")
            h["Content-Type"] = "application/json"
        elif file is not None:
            data = open(file, "rb")
            h["Content-Type"] = "application/octet-stream"
            h["Content-Length"] = str(os.path.getsize(file))
        try:
            req = urllib.request.Request(url, data=data, headers=h, method=method)
            try:
                with urllib.request.urlopen(req, timeout=600) as r:
                    status, raw = r.status, r.read()
            except urllib.error.HTTPError as e:
                status, raw = e.code, e.read()
        finally:
            if hasattr(data, "close"):
                data.close()
        try:
            return status, (json.loads(raw.decode("utf-8")) if raw else None)
        except ValueError:
            return status, None


class Deps:
    """Everything the tests replace."""

    def __init__(self, git, api, repo, token="", now=time.time):
        self.git = git
        self.api = api
        self.repo = repo
        self.token = token
        self.now = now
        self.root = Path(git.cwd)
        self.joined = {}  # file name -> file joined from its parts (temporary, outside the repository)
        self.tmp = None

    def temp_folder(self):
        if self.tmp is None:
            self.tmp = Path(tempfile.mkdtemp(prefix="release-", dir=os.environ.get("RUNNER_TEMP") or None))
        return self.tmp

    def clean(self):
        if self.tmp is not None:
            shutil.rmtree(self.tmp, ignore_errors=True)
        self.tmp, self.joined = None, {}

    def scrub(self, text):
        text = str(text)
        if self.token:
            for secret in (self.token, base64.b64encode(f"x-access-token:{self.token}".encode()).decode()):
                text = text.replace(secret, "***")
        return text

    def log(self, text):
        print(self.scrub(text), flush=True)

    def utc(self):
        return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(self.now()))


def _api_msg(status, obj):
    m = obj.get("message") if isinstance(obj, dict) else None
    return f"HTTP {status}" + (f": {m}" if m else "")


def _call(deps, what, method, path, body=None, file=None, ok=(200, 201, 204)):
    """An API call; a status outside `ok` or a network exception is a Failure(what)."""
    try:
        status, obj = deps.api.request(method, path, body=body, file=file)
    except Exception as e:
        raise Failure(what, f"{method} request failed: {deps.scrub(e)}")
    if status not in ok:
        raise Failure(what, f"{method} request failed ({_api_msg(status, obj)})")
    return status, obj


# ── the checks ────────────────────────────────────────────────────────────────────────────────

def _manifest(raw, branch):
    """Check 1: (manifest, trial)."""
    if not re.fullmatch(r"[A-Z]+", PREFIX):
        raise Failure("1", f'the tag prefix "{PREFIX}" must be made of capital letters only (TAG_PREFIX of the action)')
    pub = re.fullmatch(r"release/(" + re_tag().pattern + r")", branch)
    trial = bool(RE_TRIAL_BRANCH.fullmatch(branch))
    if not pub and not trial:
        raise Failure("1", f'branch "{branch}" is neither release/{PREFIX}-V<x.y.z> nor release/trial-<name>')
    try:
        m = json.loads(raw)
    except ValueError as e:
        raise Failure("1", f"manifest.json is not valid JSON ({e})")
    if not isinstance(m, dict) or set(m) != set(MANIFEST_KEYS):
        raise Failure("1", f"the keys of manifest.json are exactly {', '.join(MANIFEST_KEYS)}")
    if not isinstance(m["tag"], str) or not re_tag().fullmatch(m["tag"]):
        raise Failure("1", f"the manifest tag has the form {PREFIX}-V<x.y.z>")
    if not isinstance(m["title"], str) or not m["title"].strip():
        raise Failure("1", "the manifest title is a non-empty string")
    if not isinstance(m["commit"], str) or not RE_COMMIT.fullmatch(m["commit"]):
        raise Failure("1", "the manifest commit has 40 lowercase hexadecimal characters")
    if not isinstance(m["assets"], list):
        raise Failure("1", "the manifest files are a list")
    for a in m["assets"]:
        if (not isinstance(a, dict) or set(a) != set(FILE_KEYS) or not isinstance(a["name"], str)
                or isinstance(a["size"], bool) or not isinstance(a["size"], int) or not isinstance(a["sha256"], str)
                or not RE_SHA.fullmatch(a["sha256"])):
            raise Failure("1", "each manifest file is {name, size (integer), sha256 (64 hex)} and nothing else")
    if pub and pub.group(1) != m["tag"]:
        raise Failure("1", f"branch {branch} does not name the manifest tag, {m['tag']}")
    return m, trial


def _check_commit(deps, m, trial):
    """Check 2."""
    git, c = deps.git, m["commit"]
    if git.run("cat-file", "-e", f"{c}^{{commit}}", check=False).returncode != 0:
        raise Failure("2", f"commit {c} is not in the repository")
    if git.run("merge-base", "--is-ancestor", c, "HEAD", check=False).returncode != 0:
        raise Failure("2", f"commit {c} is not an ancestor of the branch head")
    names = [n for n in git.run("diff", "--name-only", "--no-renames", "-z", c, "HEAD").stdout.split("\0") if n]
    outside = [n for n in names if not n.startswith(FOLDER + "/")]
    if outside:
        raise Failure("2", f"the branch changes files outside {FOLDER}/: {', '.join(outside[:5])}")
    p = git.run("fetch", "--quiet", "origin", "+refs/heads/main:refs/remotes/origin/main", check=False)
    head = git.run("rev-parse", "refs/remotes/origin/main", check=False).stdout.strip() if p.returncode == 0 else ""
    if head != c and not trial:
        raise Failure("2", f"commit {c} is not the head of main ({head or 'main not readable'})")
    return (f"the commit is an ancestor of the head, only {FOLDER}/ changes; the commit is the head of main: "
            + ("yes" if head == c else "no"))


def _changelog(deps, m):
    p = deps.git.run("show", f"{m['commit']}:CHANGELOG.md", check=False)
    return p.stdout if p.returncode == 0 else None


def _check_changelog(deps, m):
    text, start = _changelog(deps, m), f"## {m['tag']} — "
    if text is None:
        raise Failure("3", "CHANGELOG.md not found at the commit")
    if not any(line.startswith(start) for line in text.splitlines()):
        raise Failure("3", f'the CHANGELOG.md of the commit has no title starting with "{start}"')
    return f"CHANGELOG title for {m['tag']} found"


def _check_tag(deps, m):
    tag, repo = m["tag"], deps.repo
    try:
        status, obj = deps.api.request("GET", f"/repos/{repo}/git/ref/tags/{tag}")
    except Exception as e:
        raise Failure("4", f"GET request failed: {deps.scrub(e)}")
    if status == 200:
        raise Failure("4", f"tag {tag} already exists")
    if status != 404:
        raise Failure("4", f"cannot read tag {tag} ({_api_msg(status, obj)})")
    page = 1
    while True:
        _, lst = _call(deps, "4", "GET", f"/repos/{repo}/releases?per_page=100&page={page}", ok=(200,))
        if not isinstance(lst, list):
            raise Failure("4", "unexpected answer when listing releases")
        if any(r.get("tag_name") == tag for r in lst):
            raise Failure("4", f"a release (maybe a draft) already carries the tag {tag}")
        if len(lst) < 100:
            break
        page += 1
    return f"tag {tag} is free"


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _parts(folder, name):
    """The parts "<name>.partNNN" present: sorted list of (number, path)."""
    pattern = re.compile(re.escape(name) + r"\.part(\d{3})")
    found = [(int(mo.group(1)), p) for p in (folder.iterdir() if folder.is_dir() else [])
             for mo in [pattern.fullmatch(p.name)] if mo and p.is_file()]
    return sorted(found)


def _check_files(deps, m):
    folder = deps.root / FOLDER / "assets"
    if not m["assets"]:
        raise Failure("5", "the manifest names no file")
    names = [a["name"] for a in m["assets"]]
    if len(set(names)) != len(names):
        raise Failure("5", "a file is named twice")
    expected = set()
    for a in m["assets"]:
        n = a["name"]
        if not RE_FILE.fullmatch(n) or re.search(r"\.part\d{3}$", n):
            raise Failure("5", f'the file name "{n}" is not allowed')
        f, parts = folder / n, _parts(folder, n)
        if f.is_file() and parts:
            raise Failure("5", f"file {n} is there both whole and in parts")
        if parts:
            for i, (num, p) in enumerate(parts, 1):
                if num != i:
                    raise Failure("5", f"{n}: the parts do not follow each other from part001 ({p.name})")
                expected.add(p.name)
            f = deps.temp_folder() / n
            with open(f, "wb") as out:
                for _, p in parts:
                    with open(p, "rb") as src:
                        shutil.copyfileobj(src, out, 1 << 20)
            deps.joined[n] = f
        elif not f.is_file():
            raise Failure("5", f"file {n} is not in {FOLDER}/assets/")
        else:
            expected.add(n)
        size = f.stat().st_size
        if size != a["size"]:
            raise Failure("5", f"{n}: size {size}, the manifest says {a['size']}")
        if size >= MAX_SIZE:
            raise Failure("5", f"{n} is 2 GiB or more")
        if _sha256(f) != a["sha256"]:
            raise Failure("5", f"{n}: the sha256 is not the manifest's")
    extra = sorted(p.name for p in folder.iterdir() if p.name not in expected) if folder.is_dir() else []
    if extra:
        raise Failure("5", f"files in {FOLDER}/assets/ outside the manifest: {', '.join(extra[:5])}")
    return f"{len(names)} file(s) match the manifest"


def _notes(deps):
    f = deps.root / FOLDER / "notes.md"
    if not f.is_file():
        raise Failure("6", f"{FOLDER}/notes.md is missing")
    try:
        text = f.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        raise Failure("6", "notes.md is not UTF-8")
    if not text.strip():
        raise Failure("6", "notes.md is empty")
    return text


def _numbers_block(text):
    """The block that follows the line "### <VERSION_NUMBERS_TITLE>" of the CHANGELOG, up to the next "## …" title
    excluded; None without this line before such a title, or if the block is empty."""
    lines = text.splitlines()
    try:
        start = lines.index(f"### {VERSION_NUMBERS_TITLE}")
    except ValueError:
        return None
    block = []
    for line in lines[start + 1:]:
        if line.startswith("## "):
            break
        block.append(line)
    else:
        return None
    return "\n".join(block).strip() or None


def _check_numbers(deps, m, notes):
    source = _numbers_block(_changelog(deps, m) or "")
    if source is None:
        raise Failure("7", f'the CHANGELOG.md of the commit has no "### {VERSION_NUMBERS_TITLE}" block before "## Unreleased"')
    lines = notes.splitlines()
    start = max((i for i, line in enumerate(lines) if line == f"## {VERSION_NUMBERS_TITLE}"), default=None)
    if start is None:
        raise Failure("7", f'notes.md has no "## {VERSION_NUMBERS_TITLE}" paragraph')
    if "\n".join(lines[start + 1:]).strip() != source:
        raise Failure("7", f'the "{VERSION_NUMBERS_TITLE}" paragraph of notes.md is not the CHANGELOG header')
    return f'the "{VERSION_NUMBERS_TITLE}" paragraph repeats the CHANGELOG header'


def checks(deps, branch, raw, lines):
    """The seven checks in order; one line per check run added to `lines`; Failure at the first one failing.
    Returns (manifest, trial)."""
    def line(n, state, msg):
        lines.append(f"{n}. {state} - {msg}")

    try:
        m, trial = _manifest(raw, branch)
        line(1, "OK", f"branch {branch}, tag {m['tag']}")
        line(2, "OK", _check_commit(deps, m, trial))
        line(3, "OK", _check_changelog(deps, m))
        line(4, "OK", _check_tag(deps, m))
        line(5, "OK", _check_files(deps, m))
        notes = _notes(deps)
        line(6, "OK", "notes.md is not empty")
        line(7, "OK", _check_numbers(deps, m, notes))
    except Failure as e:
        line(e.what, "FAILED", deps.scrub(e.message))
        raise
    return m, trial


# ── the publication ───────────────────────────────────────────────────────────────────────────

def _tag_on(deps, tag):
    """The sha of the commit the tag points to (follows an annotated tag)."""
    _, ref = _call(deps, "read-back", "GET", f"/repos/{deps.repo}/git/ref/tags/{tag}", ok=(200,))
    obj = (ref or {}).get("object") or {}
    if obj.get("type") == "tag":
        _, t = _call(deps, "read-back", "GET", f"/repos/{deps.repo}/git/tags/{obj.get('sha')}", ok=(200,))
        obj = (t or {}).get("object") or {}
    return obj.get("sha")


def publish(deps, branch, m, state):
    """The five steps. `state` tells the caller what is left to clean: {'draft': id, 'published': bool}."""
    repo, tag, c = deps.repo, m["tag"], m["commit"]
    notes = (deps.root / FOLDER / "notes.md").read_text(encoding="utf-8")
    _, rel = _call(deps, "step 1 (draft)", "POST", f"/repos/{repo}/releases",
                   body={"tag_name": tag, "target_commitish": c, "name": m["title"], "body": notes,
                         "draft": True, "prerelease": False})
    rid = (rel or {}).get("id")
    if not rid:
        raise Failure("step 1 (draft)", "the answer carries no release id")
    state["draft"] = rid
    up = (rel.get("upload_url") or "").split("{")[0] or f"https://uploads.github.com/repos/{repo}/releases/{rid}/assets"
    for a in m["assets"]:
        _call(deps, f"step 2 (upload of {a['name']})", "POST", f"{up}?name={urllib.parse.quote(a['name'])}",
              file=deps.joined.get(a["name"]) or deps.root / FOLDER / "assets" / a["name"])
    _, lst = _call(deps, "step 2 (read back the files)", "GET", f"/repos/{repo}/releases/{rid}/assets?per_page=100",
                   ok=(200,))
    seen = sorted((x.get("name"), x.get("size")) for x in (lst or []))
    wanted = sorted((a["name"], a["size"]) for a in m["assets"])
    if seen != wanted:
        raise Failure("step 2 (read back the files)", f"files of the draft {seen} ≠ manifest {wanted}")
    _call(deps, "step 3 (publish)", "PATCH", f"/repos/{repo}/releases/{rid}", body={"draft": False, "make_latest": "true"})
    state["published"] = True
    _, rel = _call(deps, "step 4 (read back the release)", "GET", f"/repos/{repo}/releases/tags/{tag}", ok=(200,))
    if not isinstance(rel, dict) or rel.get("draft") or rel.get("tag_name") != tag:
        raise Failure("step 4 (read back the release)", "the release is not published under the tag")
    sha = _tag_on(deps, tag)
    if sha != c:
        raise Failure("step 4 (read back the release)", f"tag {tag} points to {sha}, not to {c}")
    p = deps.git.run("push", "origin", "--delete", branch, check=False)
    if p.returncode != 0:
        raise Failure("step 5 (delete the branch)", deps.scrub((p.stderr or p.stdout).strip()))


def _push(deps, branch, name, text, message):
    """Commits .release/<name> (author: the bot) and pushes it to the branch; a failure goes to the log."""
    try:
        (deps.root / FOLDER).mkdir(exist_ok=True)
        (deps.root / FOLDER / name).write_text(deps.scrub(text), encoding="utf-8", newline="\n")
        g = deps.git
        g.run("add", "-f", "--", f"{FOLDER}/{name}")
        g.run("-c", f"user.name={BOT_NAME}", "-c", f"user.email={BOT_MAIL}", "commit", "-q", "-m", message)
        g.run("push", "origin", f"HEAD:refs/heads/{branch}")
    except Exception as e:
        deps.log(f"could not push {name} to {branch}: {e}")


def _clean_draft(deps, rid):
    """Deletes the release `rid` only if it reads back as still a draft: a publication that timed out on the client side
    may have succeeded at GitHub, and a public release is never deleted. Returns the sentence of the report."""
    try:
        _, rel = _call(deps, "read back before cleaning", "GET", f"/repos/{deps.repo}/releases/{rid}", ok=(200,))
    except Failure as e:
        return f"The draft could not be read back; nothing is deleted: {deps.scrub(e.message)}"
    if not isinstance(rel, dict) or rel.get("draft") is not True:
        return "The release read back as published (or unreadable): it is left as it is, nothing is deleted."
    try:
        _call(deps, "delete the draft", "DELETE", f"/repos/{deps.repo}/releases/{rid}")
        return "The draft release was deleted."
    except Failure as e:
        return f"The draft release could not be deleted: {deps.scrub(e.message)}"


def run(deps, branch):
    """Exit code: 0 or 1. The joined files are deleted at the end, success or failure."""
    try:
        return _run(deps, branch)
    finally:
        deps.clean()


def _run(deps, branch):
    manifest = deps.root / FOLDER / "manifest.json"
    if not manifest.is_file():
        deps.log("Waiting for the manifest (.release/manifest.json): nothing to do.")
        return 0
    lines, state = [], {}
    trial = branch.startswith("release/trial-")
    try:
        try:
            raw = manifest.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            raw = ""
        m, trial = checks(deps, branch, raw, lines)
        for line in lines:
            deps.log(line)
        if trial:
            _push(deps, branch, "CHECK.md", "\n".join(lines) + "\n", "Release trial: all checks pass")
            return 0
        publish(deps, branch, m, state)
        deps.log(f"Release {m['tag']} published; branch {branch} deleted.")
        return 0
    except Failure as e:
        message = deps.scrub(e.message)
        for line in lines:
            deps.log(line)
        deps.log(f"FAILED at {e.what}: {message}")
        if trial:
            _push(deps, branch, "CHECK.md", "\n".join(lines) + "\n", "Release trial: a check fails")
            return 1
        after = ""
        if state.get("draft") and not state.get("published"):
            after = _clean_draft(deps, state["draft"])
        elif state.get("published"):
            after = "The release was already published; it is left as it is."
        text = (f"# Release failed\n\n- Check or step: {e.what}\n- Message: {message}\n"
                + (f"- {after}\n" if after else "") + f"- Time (UTC): {deps.utc()}\n")
        _push(deps, branch, "FAILED.md", text, "Release failed: see .release/FAILED.md")
        return 1


def main():
    token = os.environ.get("GITHUB_TOKEN", "")
    deps = Deps(Git(os.getcwd()), Api(token, os.environ.get("GITHUB_API_URL", DEFAULT_API)),
                os.environ["GITHUB_REPOSITORY"], token)
    return run(deps, os.environ["GITHUB_REF_NAME"])


if __name__ == "__main__":
    sys.exit(main())
