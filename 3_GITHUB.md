# GITHUB IN THE METHOD
### The repositories, their structure, the circuit of a batch, what does not get through from a session

*The repositories replace everything that used to be uploaded: the code, the living docs, the briefs and the reports.
A PL or dev session starts from a clone and leaves by a push. The sandbox keeps nothing from one session to the next:
everything is rebuilt from the repositories.*

---

## 1 · The families of repositories

| repository | visibility | holds | who writes there |
|---|---|---|---|
| **`<owner>/<Project>`** — the living docs | private | [`README.md`](templates/living-docs-repo/README.md); `Method/METHOD_<P>.md`; `<Folder>/`: checkpoint, decision log, plan, `workstreams.yaml`, statuses of the subprojects; `<Folder>/expected/<version>/`; `<Folder>/pl_tools/`; `<Folder>/Archives/` (frozen: the archiving of accepted workstreams writes `WORKSTREAMS_<YYYY-MM>.yaml` there, the PL the rest) | **PL sessions only** |
| **`<owner>/<Project>-App`** — the code | **public** (or private, if you choose so) | the code at the root; `bench/` if it names no one; `.gitattributes`, `.gitignore`, [`CHANGELOG.md`](templates/code-repo/CHANGELOG.md) | the PL on `main` (merge); the dev on the branch of its batch |
| **`<owner>/<Project>-Batches`** — the batches | private | `DEV_PROMPT_<P>.md` at the root; `batches/<version>/`: brief, addenda, stops, report, mock-up | the PL (prompt, brief, addenda); the dev on the branch of its batch (stops, report) |

**The code repository is public**, the usual case (GitHub Pages, open license): **the dev prompt and `batches/` never go there** — they
name the owner, describe the method and cite the decision log. They go into the batches repository, private (the circuit: §6 B). A file
pushed to a public repository stays there in the history even if removed afterwards: the rule holds **from the first
commit**.

**The code stays private**: `<Project>-App` is private, and the batches repository becomes optional; without it, the dev
prompt and `batches/` live in `<Project>-App`, on the same branches.

**Why the living docs are apart**: the dev reads the whole code repository and the batches one; the acceptance expected results, the pending decisions
and the other workstreams are therefore elsewhere, in the living docs, which stay with the PL. **The dev does not read
them — that is a rule of its prompt, not a wall**: it inherits the session's repositories ([`CLAUDE_DEPENDENCIES.md`](CLAUDE_DEPENDENCIES.md)).

**One more family, optional — the orders repository**: when the project has a production server and a server runner
([`templates/SERVER_RUNNER.md`](templates/SERVER_RUNNER.md)), the PL deploys there through orders.

| repository | visibility | holds | who writes there |
|---|---|---|---|
| **`<owner>/<Project>-Orders`** — the orders | private | `ordres/<id>.json` (orders); `resultats/<id>.md` (reports); `LISEZ_MOI.md`, the order format | **the PL** (the orders) and **the server** (the reports, through a deploy key with write access to this repository only); **never the dev** |

The server reads the code repository through a second deploy key, **read-only**. Each PL who deploys attaches the orders
repository with write access (its clone: `templates/METHOD.md` §4a); the dev does not attach it. An order is never rewritten; its identifier is taken by the
push, like a decision number.

---

## 2 · The structure of the code repository and the batches repository

```
<Project>-App/
├── <the delivered code>       ← exactly what the deployment archive holds
├── CHANGELOG.md               ← in the archive
├── bench/                     ← export-ignore: the measuring tooling, its README first
├── .github/workflows/release.yml, tools/release.py  ← export-ignore: the release action (deliverable published by release)
├── .gitattributes             ← export-ignore of itself too
└── .gitignore

<Project>-Batches/             ← private; without it (private code), these two entries live in <Project>-App, as export-ignore
├── DEV_PROMPT_<P>.md          ← the dev's standing command
└── batches/
    └── v<X.Y>/            ← or <batch name>/ for a deliverable published by release (no release version per batch)
        ├── BRIEF.md           ← the PL, a single commit on the batch's branch
        ├── ADDENDUM_<n>.md    ← the PL, to lift a stop or a gap, before hand-over
        ├── STOP_<n>.md        ← the dev, before stopping
        ├── MOCKUP_<n>.md      ← the dev, before stopping on a requested mock-up (one line per image, the fingerprint of the rendered code)
        ├── DEV_REPORT.md      ← the dev, after the delivery commit
        └── mock-up/            ← the PL's mock-up, or the images the dev renders and the PL shows
```

**`.gitattributes`** (template in `templates/code-repo/`):

```
bench/              export-ignore
batches/            export-ignore
DEV_PROMPT_*.md     export-ignore
.gitattributes      export-ignore
.github/            export-ignore
tools/release.py    export-ignore
```

**The deployment archive is `git archive` of the delivery commit**: `bench/`, `batches/` and the prompt do not get into
it. It is what the dev measures, what the PL re-measures, and what you deploy — the same one, byte for byte.

---

## 3 · The circuit of a batch, through the branches

*With the batches repository, the batch's branch exists in both repositories, under the same name: the brief, the
addenda, the stops and the report are pushed to `<Project>-Batches`, the code and its delivery to `<Project>-App` (§6 B).
Without it, everything fits on a single branch, as below.*

```
main ────●──────────────────────────────────────────●  (fast-forward after your validation)
          \                                        /
batch/vX.Y ●─ BRIEF ─ … work … ─ DELIVERY ─ REPORT
              (PL)    (dev)      (dev)      (dev)
                         └ STOP_1 (dev) ─ ADDENDUM_1 (PL) ┘  if needed
                         └ MOCKUP_1 (dev) ─ verdict (PL, word for word) ┘  if the brief asks for it
```

1. **The PL creates `batch/v<X.Y>` from the head of `main`** (for a fix to a handed-over version: from the head of that batch's branch) and pushes **a single commit** to it:
   `batches/v<X.Y>/BRIEF.md` (and its mock-up if there is one). The brief names the base commit (the head of `main`, or of the handed-over batch's branch) and its branch. *A deliverable published by release has no release version per batch (except its dev number, method §2, step 6): the
   branch is `batch/<batch name>` and the folder `batches/<batch name>/`.*
2. **The PL launches the dev as a sub-agent** ([`templates/DEV_COMMAND.md`](templates/DEV_COMMAND.md)): model and effort from the brief, clone in a
   separate folder (`/home/claude/dev_<batch>/`, never at the paths of the PL's copies), nothing else in context; the
   standing conditions are in the dev prompt, and **the dev talks only to the PL**; **it pushes its branch at every step**. *Fallback: a line you paste into a new
   conversation.*
3. **A stop**: the dev pushes its branch with `STOP_<n>.md` and stops. The PL reads it, pushes `ADDENDUM_<n>.md` on the
   same branch, relaunches the dev by message. **A mock-up requested from the dev goes through a stop**: it pushes the
   images and `MOCKUP_<n>.md` and stops; the PL looks at them, shows them to you, then relaunches the same sub-agent with
   your verdict, word for word.
4. **The delivery**: the dev pushes its delivery commit, **then** `DEV_REPORT.md` in a separate commit (the report
   does not enter the archive, the hash does not depend on it).
5. **The acceptance**: the PL redoes `git archive` of the delivery commit, re-measures cold, rereads the diff, looks at
   the renders. It hands you the deliverable under its exact name, with its sha256.
6. **After your validation in production**: `git push origin batch/v<X.Y>:main` — **fast-forward, never `--force`**.
   Then the close-out of the living docs, a commit “Batch v<X.Y> closed” in the living-docs repository ⟨, the mirror in
   the project⟩. *(A deliverable published by release has neither a release version (except its dev number) nor a validation in production per batch: the
   merge follows the acceptance, and the release is made at your request.)*

**One delivery = one new number** (a deliverable deployed per batch; a deliverable published by release carries no
release version per batch, except its dev number): a fix or trial feedback after a hand-over makes a batch of the next version (the rule and its reason: [`templates/METHOD.md`](templates/METHOD.md) §2, step 6), on its
own branch **started from the handed-over batch's branch** (the brief names it as its base; the dev's `release` script gives the next version there), one commit and one report each. An addendum under the same version only
serves while nothing has been handed over or deployed.

---

## 4 · The PL in the living-docs repository

- It attaches it (`add_repo`, `push` access) and clones it at the start of the session: **it is its working copy**.
- `git pull` before writing, `git fetch origin main` before pushing.
- It edits by targeted replacements; **a document's version is in its header, the history in git**; file
  names stay stable.
- **A single PL, independent modules, or linked modules with a coordinator**: [`GUIDE.md`](GUIDE.md) §2a says what applies in
  each case.
- **Several PLs can share the living docs**, one per domain (method §1a): each its own checkpoint and baton; decision
  log, plan and workstreams append-only; a decision number is reserved by a push; a deliverable has a single batch in flight, its
  version is computed when the batch takes it (deployed per batch) or does not exist per batch (released: method §2, step 6);
  **taking a deliverable is checked before and after the push** (method §1a); `pull` before every write, a conflict shows
  at the `pull` instead of being overwritten.
- **A commit carries only the paths of whoever writes it** (method §1a, principle 6): `git add` names its files, never `-A`,
  `.` nor `commit -a`, and before the push `git diff --cached --name-status` shows only them — a `D` or an `M` outside
  its own stops everything.
- **The mirror in the project** (an extension, `CORE.md` §6: when a conversation without a clone must read the living docs) is
  **reduced**: the product sheet and the checkpoints, copied over at close-out if they changed; the method, the decision
  logs and the design docs are read in the repository (method §6). Each file is copied over with the project tool by sending
  the file from the clone (`project_write` with `local_path`), under the same name, **after reading it at the same path**:
  the tool refuses to replace a document the conversation has not read (method §6). **Never from the text the project
  tool returns**: it returns everything as text, with no byte-exact proof. A GitHub “Sync now” of the project is not
  automatic — the mirror by the PL spares you that action.
- It says in its answer what it wrote: repository, commit, path.

---

## 5 · What does not get through from a session — and the other pitfalls

| pitfall | what happens | the remedy |
|---|---|---|
| **Tags and releases** | pushing a tag gets cut off, the API answers 403; a branch, on the other hand, goes through | **the repository's release action** sets them: on your line `go release <TAG> <short commit>`, the PL pushes `release/<TAG>`, the action checks then publishes (method §2, step 6; template `templates/code-repo/`); a published release is modified only on GitHub, by you |
| **Branch deletion** | 403 refusal | **once the clean-up action is tooled** (a short batch per repository: a scheduled action that deletes each finished branch — merged, or release published — after a week, never `main` nor a protected branch), **no deletion is asked of the owner** and no checkpoint lists any; a branch kept “not merged” stays, harmless, unless it blocks a batch. **As long as it is not**, the finished branches are deleted by you, by hand, in a batch. |
| **Repository creation** | impossible from a session | you create the empty repository; the session attaches it |
| **One repository per session** | each session attaches its repositories (`add_repo`) | one clone at a time, generous command timeout |
| **Attachment not asked for** | a session's safeguard refuses a repository you have not asked for in so many words | **a domain's fixed line names all its repositories**, with push access: the line you paste stands for the request; one more repository along the way, the session asks you for it in a ready line (“tell me “attach X””) |
| **Dev session opened by hand** | it may fail to attach a private repository | the PL's sub-agent inherits the repositories of their session |
| **Single-branch clone** | `git fetch origin main` does not create `origin/main` | write `git fetch origin main:refs/remotes/origin/main` |
| **Batch branch tracking `origin/main`** | the end-of-turn hook believes there are unpushed commits | set `branch.<batch>.merge` and add the branch to `remote.origin.fetch` |
| **Attribution lines** | the session imposes its lines in the commits | **each party puts its own** (the dev its own, never the PL's); on a public repository, they show: be aware of it |
| **A commit that carries other people's files** | `git add -A` or `commit -a` in a shared repository takes along or deletes what is not one's own *(sixteen files of two other domains deleted by one commit)* | `git add` names its paths; `git diff --cached --name-status` before the push (method §1a, principle 6) |
| **Secrets** | a pushed `.env` is published forever | only `.env.example` holds values, dummy ones; check before the first push; **secret protection at push**, on the account and on the repository (the clicks: [`CORE.md`](CORE.md) §2) — it only blocks pushes to **public** repositories; for a private repository, push protection only exists in a **paid organization** (GitHub Team or Enterprise), **not on a personal account**: **the only safeguard is then the test bench's scan** (gate P12 of the dev prompt) |
| **`main` without protection** | a force-push or a deletion of `main` is possible | **a branch rule** that blocks both (the clicks: [`CORE.md`](CORE.md) §2). *On a free account, GitHub does not apply it to private repositories; **GitHub Pro, a personal subscription of a few dollars a month, applies it** — that is the option, and what it protects: `main` against force-push and deletion. Without it, public repositories can be protected; private ones keep the written rule (the dev pushes only its branch).* |
| **`dist/` folder ignored but tracked** | `git add` does not pick it up | `git add -f` |
| **HTTP 413 rejection on push** | a push from a shallow clone that has not run `fetch` sends the whole tree, which the proxy refuses for its size (it is not a fast-forward refusal) | `git fetch origin main` before pushing |
| **Case of the repository name** | the session clones in lowercase | both work; the canonical address is the one from creation |

---

## 6 · Variants

**A · Project without code** (documentation, campaign, data): a single repository, the living-docs one; the deliverables
live there under `deliverables/`, versioned by commit. No dev sub-agent if the PL produces only documents — the rule
“the PL does not write what is delivered” applies to code, not to documentation, which the PL may edit with your
authorization.

**B · Public code, the usual case** (open license, GitHub Pages): **three repositories**, which you create empty before the bootstrap.

| repository | visibility | holds |
|---|---|---|
| `<Project>` | private | the living docs, as usual |
| `<Project>-App` | **public** | the code, its tests, the test bench if it names no one, `.gitattributes`, `.github/` — and nothing else |
| `<Project>-Batches` | private | `DEV_PROMPT_<P>.md` at the root; `batches/<batch>/` (brief, addenda, stops, report, mock-up) on the branch `batch/<batch>` |

- **The circuit**: the PL pushes the brief to `batch/<batch>` of the batches repository; it names the commit of the
  public repository the code starts from. The dev reads the prompt and the brief in the batches repository, clones the
  public repository, pushes the code there on its own branch `batch/<batch>`, and pushes stops and report to the batches
  repository. The sub-agent inherits the three repositories.
- **The dev does not read the living docs** (a rule of its prompt, not a wall): that is why the prompt and the batches do not go into the living-docs
  repository, where the acceptance expected results are.
- **A simple tool can do without a dev prompt**: the brief is then enough on its own, and names the functions to read
  in a large build file.
- After your validation: fast-forward of the public `main` (byte-exact to the accepted archive); **the release is made at
  your request**: the PL fixes the number by the `CHANGELOG` rule, renames the “Unreleased” section, rebuilds the
  packages and what GitHub Pages serves, then publishes it through the repository's action, on your go line (§5).
- **The PL rereads every diff pushed to the public repository**: no first name, no profile, no reference to the method,
  the decision log or another project. The attribution lines of the commits, imposed by the session, show there.
- **What surrounds the tree of a public repository is as public as it**: commit messages, branch and tag names, release
  notes, action logs — the same rules as the tree (no real name, no production data, no secret, nothing from the
  batches repository nor the living docs: neither decision number nor order identifier). The brief of a batch for a
  public repository gives the message of the delivery commit.

**C · Several subprojects**: a single living-docs repository, one folder per subproject, a single decision log and a
single `workstreams.yaml` (a `module` field), one status per subproject; one code repository per deliverable deployed
separately.

- **A single batches repository for the whole suite** (`<Project>-Batches`, private), even when there are several code
  repositories, public or private: each batch carries **a module prefix** there — branch `batch/<prefix>-<batch>`, folder
  `batches/<prefix>-<batch>/` — and its code starts from the module's code repository, on `batch/<batch>`. The modules'
  dev prompts live there too, at the root. A private code repository gains from it: it then holds only the code and
  the test bench.
- **Why a single one**: one `-Batches` per code repository multiplies the attachments, the clones and the circuit rules;
  a single one keeps one rule for all, and the PL has only one place to file briefs and reports.
- **Forming it after the fact**: start from the history of an existing `-Batches` (fast-forward onto the new, empty
  repository), copy the other batch folders in one commit, check every tree hash (`git rev-parse <ref>:batches/<x>`),
  and remove `batches/` from the code repository while checking that the list (path, mode, sha256) of `git archive`
  does not change. Folders already closed keep their name; only the upcoming batches take the prefix.

---

## 7 · What never goes into a repository

*And in a public repository, in addition: the dev prompt and `batches/` (§6 B).*

- secrets, tokens, passwords, real `.env` files (the account's secret protection at push only covers public repositories: §5);
- production data (logs, dumps, exports): they are uploaded into the session that needs them;
- images for you to validate: they go through the conversation (or into `batches/<version>/mock-up/` when the
  brief orders them).
