# GLOSSARY — the words of the PL method
### 26 November 2026 · one term, one or two lines, the document where it lives

*The paths are those of the package. To start, you only need the terms of the first part: the core ([`CORE.md`](CORE.md)) uses all
of them; the other parts serve when you add an extension (table of `CORE.md` §6).*

---

## 1 · The people and the sessions

| term | what it is | where it lives |
|---|---|---|
| **owner** | you: the one who decides and validates on screen, and gives the go of a release (the repository's action publishes it). They talk only to the PL (or to the coordination). | `CORE.md` §1; [`skill/SKILL.md`](skill/SKILL.md) §2 |
| **holder** | the session that keeps a file — the French *propriétaire*: the only one that writes a file that is not append-only (the method, the dev prompt, a checkpoint). The arbiter and the controller report to it; they never correct. Never the owner, which is you. | `templates/METHOD.md` §1a (principle 5) |
| **PL** (project lead) | the long Opus session that decides with you, measures, writes the briefs, launches the dev, accepts, closes and keeps the living docs. It does not write the delivered code. | `CORE.md` §1; [`templates/METHOD.md`](templates/METHOD.md) §1 |
| **dev** | the session (default model and effort: the method §6) that executes a brief, one batch at a time. It talks only to the PL: through what it pushes and through its final reply. | [`templates/DEV_PROMPT.md`](templates/DEV_PROMPT.md); `skill/SKILL.md` §6 |
| **sub-agent** | a session the PL launches from its own (Agent tool), without its context, with a command in four parts. The dev is one; a delegated reading is another. | [`templates/DEV_COMMAND.md`](templates/DEV_COMMAND.md) §A; [`CLAUDE_DEPENDENCIES.md`](CLAUDE_DEPENDENCIES.md) |
| **external dev** | a runner that is not a Claude sub-agent (another AI tool, a person), triggered by you: it talks to the PL only through what it pushes, builds one part of a two-part batch (its files in `_EXT`) and is accepted cold. An extension. | `templates/METHOD.md` §2 (step 2); [`templates/EXTERNAL_DEV_PROMPT.md`](templates/EXTERNAL_DEV_PROMPT.md) |
| **temporary PL** | a second PL on the same product (`-2`), to empty a long queue: whole groups, no new workstream; it closes when its queue is empty. | `templates/METHOD.md` §1a |
| **coordination** (the coordinator) | the session that keeps the method, the domain table, the launching of PLs, the package, the living-docs tooling, the arbiter and the controller. It briefs no product batch. | [`GUIDE.md`](GUIDE.md) §2a; `templates/METHOD.md` §1a |
| **domain** | a PL, its scope, its checkpoint and its baton. One line of the domain table. | `templates/METHOD.md` §1a; `templates/domains.yaml` |

## 2 · The batch, from the brief to the close-out

| term | what it is | where it lives |
|---|---|---|
| **batch** | a dev's unit of work: a brief, a `batch/v<X.Y>` branch (or `batch/<batch name>` for a deliverable published by release), a delivery commit, a report. | [`3_GITHUB.md`](3_GITHUB.md) §3; `templates/METHOD.md` §2 |
| **brief** | a batch's self-contained document: what it does, what does not move, the exact list of allowed files, criteria as deltas against the base, the stops. The dev starts from it. | [`templates/BRIEF.md`](templates/BRIEF.md); `templates/METHOD.md` §3 |
| **pre-brief** | the rules, criteria and texts of a batch that has not yet taken its deliverable, with no version and no expected results; it becomes the brief when the batch takes it. | `templates/METHOD.md` §1a |
| **addendum** | `ADDENDUM_<n>.md`, written by the PL to lift a stop or correct a gap, as long as nothing has been handed over or deployed. | [`templates/BATCH_FILES.md`](templates/BATCH_FILES.md) §A |
| **stop** | `STOP_<n>.md`, written by the dev when a point is ambiguous, impossible or contrary to the actual state: it stops instead of deciding. A justified stop is never a reproach. | `templates/BATCH_FILES.md` §B |
| **validated concept** | for a new screen, module or function: what the user does there, what they see there, what is outside the batch — validated by the owner before the launch; the creative detail stays with the PL. | `templates/METHOD.md` §3; `CORE.md` §3 |
| **mock-up** | the render of a screen before it is built: either the PL's, made through the real code; or requested from the dev, who delivers it through a stop (`MOCKUP_<n>.md`). | `templates/METHOD.md` §2 and §3a |
| **interface charter** (living) | `<Folder>/Design/CHARTE_UI.md`: the validated charter, the table of common functions and the lexicon; a screen batch cites the lines it touches, acceptance checks them, a batch that changes one updates it. | `templates/METHOD.md` §3 |
| **test bench** | the tooling that measures an archive (files, tests, lint, fingerprints); it is built by the first batch, a tooling batch. | `CORE.md` §3; `GUIDE.md` §5 |
| **gates** | the test bench's measurements that the dev passes on its delivery (P0 to Pn). | `templates/DEV_PROMPT.md` §4 (and the gates of a low-complexity batch) |
| **expected results** | the acceptance's expected results, computed at the brief by the PL, never in a repository the dev is to read; it does not read them (a rule of its prompt, not a wall). | `templates/METHOD.md` §2 |
| **cold acceptance** | the PL re-measures independently, on `git archive` of the delivered commit: criteria as deltas, diff read against the rules, renders looked at. What the dev's report says is never copied. | `templates/METHOD.md` §4 |
| **independent review** | for a medium or high batch, or one that adds a dependency: a fresh sub-agent, of a different model than the dev, reads the diff and returns findings; the PL rules on them at acceptance. | `templates/METHOD.md` §4 |
| **close-out** | what the PL does once per accepted batch: fast-forward merge after your validation, decision log, workstreams, “Batch closed” commit, ⟨with the mirror extension: mirror in the project⟩, checkpoint. | `templates/METHOD.md` §6 |
| **train of batches** | three batches at most of one deliverable, each on one subject, that the owner validates in a single decision; the current batch is `in-flight`, those waiting for the validation are `delivered`. | [`templates/METHOD.md`](templates/METHOD.md) §2a |
| **quick batch** | a text, a rule, a word to change: under 100 lines outside tests, no new screen; its brief says on one line what it runs of the suite. | [`templates/METHOD.md`](templates/METHOD.md) §2a |
| **full suite** | all the repository's tests; once per train and before each release, or the CI run on the delivered commit where it runs. | [`templates/METHOD.md`](templates/METHOD.md) §2b |
| **bench batch** | a batch that speeds up the suite without changing the product (waits on a condition, tests in parallel, CI). | [`templates/METHOD.md`](templates/METHOD.md) §2b |
| **deliverable** | what is handed over or deployed; in the workstreams, the code repository the release comes out of. A single batch in flight per deliverable. | `templates/METHOD.md` §1a |
| **shared resource** | a machine or a piece of software only one batch at a time can occupy (your machine and its game); it is taken like a deliverable (`resource:`). | `templates/METHOD.md` §1a |
| **version** (the two *versioning regimes*) | *deployed per batch* (application in production, agent, deployer): the version is computed when the batch takes the deliverable, by the rule of the method §2, step 6 (never `main` plus one). *Released* (a tool downloaded as a package): the batch carries no release version, its branch is `batch/<batch name>`, it completes the “Unreleased” section of the CHANGELOG; the release is made at your request, published by the repository's action. One delivery = one new number. | `templates/METHOD.md` §2 (step 6), §6; [`templates/code-repo/CHANGELOG.md`](templates/code-repo/CHANGELOG.md) |
| **dev number** | `<PREFIX>-V<x.y.z>+<n>`: what runs on a server without being published, the n-th batch since the release `x.y.z`; `n` restarts at 1 at each release. Check 4 reads it as `(x, y, z, n)`. | `templates/METHOD.md` §2 (step 6); `templates/check_living_docs.py` |

## 3 · The living docs

| term | what it is | where it lives |
|---|---|---|
| **living docs** | what moves with the project: the project's method, checkpoint, decision log, plan, `workstreams.yaml`. In the living-docs repository ⟨, with the mirror extension: and as a mirror in the claude.ai project⟩; the PL writes them alone, at every closed batch. | `GUIDE.md` §2 and §4; [`templates/living-docs-repo/README.md`](templates/living-docs-repo/README.md) |
| **checkpoint** | the project's actual state, under a cap (the method §6): the entry point of every PL session. One per domain. | [`templates/CHECKPOINT.md`](templates/CHECKPOINT.md) |
| **fixed line** (fixed resume line) | the ready-to-paste message that resumes a domain in a new conversation; it names all the domain's repositories. It is at the top of the checkpoint and in the living-docs README. | `templates/CHECKPOINT.md`; `templates/living-docs-repo/README.md` |
| **baton** | the line “Session active: <short id>” at the top of a checkpoint: who is working on the domain. The short id is the last eight characters of the session identifier. It is judged by its silence, which is only information, never a forgotten session flagged; the coordination's silence is not judged. The session's model is verified at its commit: its first reply quotes the `Co-Authored-By` line. | `templates/METHOD.md` §6 (“The baton”); `skill/SKILL.md` §4 |
| **queue** | the list of what remains to be done, in the `## §<n> · The queue` section of a checkpoint; it carries only registered workstreams, cited by their id. | `templates/METHOD.md` §6; `templates/CHECKPOINT.md` |
| **handover** | the move by which a PL hands over to a new session, on the owner's agreement, which the PL recommends on the measure of the context; the thresholds are in method §6. Never with a dev in flight. | `CORE.md` §4; `templates/METHOD.md` §6 |
| **two readings** | the measure of the context: the `explain-usage` skill called twice in a row, each call alone in its request, each with its fixed argument — no chart, the second writes one line and the session resumes its task; the context is the difference of the sums `input` + `cacheWrite` + `cacheRead`. | `templates/METHOD.md` §6 (“The handover”) |
| **compaction** | the summary the product makes by itself of a long conversation: the token count drops, but the session loses what it had read. The PL says so at the top of its reply, measures, re-reads from the repository and verifies what it believes done. | `templates/METHOD.md` §6 (“The handover”) |
| **saturation sign** | what shows that a context is too full: losing the thread, contradictions, a forgotten decision. Every handover notes those it saw (or “none”). | `templates/METHOD.md` §6; `templates/CHECKPOINT.md` |
| **decision log** | the decisions, numbered D1, D2…; an entry fits under its cap (the method §6). | [`templates/DECISION_LOG.md`](templates/DECISION_LOG.md) |
| **reserved number** | a decision number is taken by pushing the “reserved” line alone; if the push is refused, take the next one. | `templates/METHOD.md` §1a |
| **plan and version log** | the roadmap, and the version log: one line per closed batch, the only source of a batch's facts (dev, duration, stops, acceptance, fingerprint, validation); elsewhere, they are cited. | [`templates/PLAN.md`](templates/PLAN.md) |
| **workstream** | an entry of `workstreams.yaml`: a subject to do, in progress or finished. Statuses: `upcoming`, `to-brief`, `in-flight` (a batch has taken the deliverable), `delivered` (a train batch delivered, waiting for the train's validation), `debt`, `accepted`. | `templates/workstreams.yaml` |
| **group** (of workstreams) | the `group:` field that brings together workstreams to be done in a single batch; a PL who briefs one takes the whole group, or says why they split it. | `templates/METHOD.md` §6; `templates/workstreams.yaml` |
| **debt** | a retained workstream that waits for a trigger (“to group with the next batch that touches such a file”) or for your presence (access to your machine). | `templates/workstreams.yaml`; `templates/METHOD.md` §3 |
| **accepted** (the `accepted` status) | the status of a workstream delivered and validated; once the delay of the method §6 is over, it moves out to the month's archive. | `templates/METHOD.md` §6 |
| **published board** | the page `workstreams.html`, fixed and with no data at all, and its *data file* `workstreams.json` next to it, published together at the same link, at the handover. | `templates/METHOD.md` §6; `templates/make_board.py` |
| **data file** | `workstreams.json`, which the generator writes next to the page; the page reads it by `fetch`. | `templates/make_board.py`; `templates/living-docs-repo/README.md` |
| **checker** | `check_living_docs.py`: the read-only check of the shared living docs (twelve checks, including 6, the page and its data against their regeneration, and 11, the `.yaml` files in valid YAML). | `templates/check_living_docs.py`; `templates/living-docs-repo/README.md` |
| **product sheet** | the checkpoint of a product that has several module PLs: what is common (ritual, test bench, circuit, pitfalls), never the state. | `templates/METHOD.md` §1a |

## 4 · The extensions, the bridge and the fallback

| term | what it is | where it lives |
|---|---|---|
| **core** | the document that is enough for an owner alone with a PL to start, and the table of extensions. | `CORE.md` |
| **extension** | what the method adds when a sign you have lived through calls for it: the extensions of `CORE.md` §6, each with its sign. | `CORE.md` §6 |
| **arbiter** | a daily GitHub Action, with no session: it checks the shared living docs and the checkpoints, files one workstream per new gap, archives, keeps its log, and fails only if it is down: its findings go to the PLs, and the controller reports on them to the owner each week. | `GUIDE.md` §2b; [`templates/ARBITER.md`](templates/ARBITER.md) |
| **one-off audit** | a look from outside the PL, on request, for every mode: a fresh session or sub-agent, read-only on the repositories, that returns evidence, a verdict, ranked findings and recommendations. | `CORE.md` §6; [`templates/AUDIT.md`](templates/AUDIT.md) |
| **safeguard** (of the session) | the check the session makes on its own moves: a write to the orders repository, a publication, the attachment of a repository only go through if the owner asked for them in the conversation; the go line and the fixed line stand for that request. | `templates/METHOD.md` §4a; [`CLAUDE_DEPENDENCIES.md`](CLAUDE_DEPENDENCIES.md) |
| **controller** | a fresh Opus session, every Monday, by scheduled task: it judges the form of the documents (contradiction, omission, duplicate, useless history) and returns findings, proved, under the cap of the method §6, as workstreams for their holder. | `GUIDE.md` §2b; [`templates/CONTROLLER.md`](templates/CONTROLLER.md) |
| **orders repository** | a private repository where the PL pushes its orders and from which the server runner pulls them; it also serves as the file-exchange bridge (`transfers/`). | `GUIDE.md` §2c; [`templates/SERVER_RUNNER.md`](templates/SERVER_RUNNER.md) §5 |
| **server runner** | a deterministic program on your production server: it executes the orders of an allow-list and pushes a report. No AI in the deployment path. | `templates/SERVER_RUNNER.md`; `templates/METHOD.md` §4a |
| **local runner** | a domain of its own: a Claude Code session open on your PC, which executes the PLs' requests without deciding, in sittings (often at night); the dialogue by files remains its fallback. | [`templates/LOCAL_RUNNER.md`](templates/LOCAL_RUNNER.md) |
| **bridge** | what the Claude app offers the PL's session for your machine: linked folders, a terminal if one is offered, the screen, which you validate. | `templates/METHOD.md` §1; `CLAUDE_DEPENDENCIES.md` |
| **fallback** (fallback line) | what serves when the normal route is missing: the line you paste into a new conversation when the PL cannot launch a sub-agent; the local runner when the bridge is missing; the hand-over of the deliverable when the server runner is silent. | `templates/DEV_COMMAND.md` §B; `templates/LOCAL_RUNNER.md` |
| **mode A / B / C** | three ways to organize: A, one PL; B, independent modules, one PL each; C, linked modules, one PL per domain and a coordination. | `GUIDE.md` §2a, §3b |
