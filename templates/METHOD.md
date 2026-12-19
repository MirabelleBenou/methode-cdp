# METHOD — <Project> · v1
### <date> · <PL session name> · drawn from the PL method package v<n>

*How a batch is decided, built, accepted and closed.*
- *It changes by version, after a batch that caught it out; each version cites the decisions in the log that ground
  it.*
- *The dev's side is in `DEV_PROMPT_<P>.md`, at the root of the code repository (`<Project>-App`) — of the
  `<Project>-Batches` repository when the code is public.*
- *It takes precedence over the `methode-cdp` skill, which carries the part common to all projects.*
- *The terms (baton, queue, batch, deliverable, living docs…) are defined in the package's [`GLOSSARY.md`](../GLOSSARY.md).*
- *It carries only what holds for all the domains: every PL re-reads it, and on the first project 40% of its text served
  only a single product (measurements, mock-up, test bench, screen pitfalls). **What is specific to a product goes to its
  product sheet** (the one the coordination keeps when a product has several PLs) **or to the checkpoint of its
  domain** — a paragraph is enough here to point to it.*

> **How to use this template** — what is in plain text is generic: keep it. What is between `⟨…⟩` is specific to the
> project: fill it in at bootstrap, or at the first batch that decides it. When copying, the links to the package become
> plain text. Delete this box.

**The repositories**:

| repository | carries | who writes to it |
|---|---|---|
| `<owner>/<Project>` (private) | the living docs: this method, the plan, the decision log, `workstreams.yaml`, the checkpoint, the expected results and the PL's scripts | the PL sessions only |
| `<owner>/<Project>-App` (⟨private / public⟩) | the code at the root (the deployment archive is `git archive` of the delivery commit), the test bench in `bench/`; ⟨private:⟩ the dev prompt and `batches/<version>/` | the PL on `main` and for the brief; the dev on the branch of their batch |
| ⟨public code only:⟩ `<owner>/<Project>-Batches` (private) | the dev prompt, `batches/<batch>/` — **never in the public repository** | the PL (brief, addenda); the dev (stops, report) |
| ⟨production server with a server runner:⟩ `<owner>/<Project>-Orders` (private) — the orders repository, **and the file-exchange bridge** (`transfers/`) | `ordres/<id>.json` (orders), `resultats/<id>.md` (reports), the order format in `LISEZ_MOI.md` (§4a); `transfers/<domain>/<edition>/`: the data produced in a session, for as long as it takes to serve it | the PL (the orders, and the transfers: whoever produces the data); the server runner (the reports); **never the dev** |

⟨Several code repositories:⟩ they share **a single `<Project>-Batches`**, and each batch there carries a module prefix
(`batch/<prefix>-<batch>`); the code starts from the module's repository, on `batch/<batch>` ([`3_GITHUB.md`](../3_GITHUB.md) §6 C).

---

## §1 · Who does what

- **The owner** decides and validates: on screen when the batch has a mock-up (the PL shows it to them), otherwise in production. ⟨With a server
  runner: they no longer drop anything; they say “go” naming the action, then validate (§4a).⟩
  - ⟨If they read on a tablet or phone, without Python: **every file is regenerated on Claude's side**; they are
    never asked to run a script or a command⟩.
  - You write to them briefly, in **numbered options with a recommendation**.
  - **A text they paste is handed over ready**, with no field to fill in; if it depends on a value still to come (a
    hash, a decision number), the session that produces it hands it over complete.
  - Every answer in which the PL decided without them ends with **“Decided without you: …”**.
  - **A purely technical decision can be delegated to them**: the PL decides, records it in the log and says so in
    its answer.
- **The PL** (Opus, long session) decides with the owner, writes the brief, launches the dev, accepts and closes. They
  reason as a developer **and** as a designer: they recommend on the code and on the visuals.
  - **They write no code of the deliverable or of the test bench. Not in a brief either**: a brief carries rules,
    criteria and the texts the user will read, never the fully written code. A fingerprint that cannot be predicted
    without writing the code is taken from the dev's account. *The one acknowledged exception: a touch-up of static
    files that their mock-up has already fixed (§3a).* *Why: otherwise the PL becomes the executor, and their text and
    the delivered code fall out of step.*
  - They write their **throwaway scripts** for measurement, probing or mock-ups, which are never passed on to the dev.
  - They may edit the **documentation** directly, with the owner's authorization.
  - **The style guides, the decision log and the design documents are kept by the PL alone**, after the owner's
    validation; the dev never touches them.
- **The dev** (a new session per batch) builds, measures cold and delivers. **The default model is in the table of
  §6; Opus for** ⟨the calculation engine, a delicate migration, writing…⟩.
  - **The PL launches them themselves, as a sub-agent of their session**: the dev starts **without the PL's context**,
    with the command of §2 as their only instruction. Their report and stops come back to the PL. **The owner talks
    only to the PL, and the dev too: it talks only to the PL**, through what it pushes and through its final reply; the
    owner does not read it.
- **Tooling is code**: a missing tool is ordered through a **tooling batch**, with a short brief. The test bench is
  maintained by the dev.
- **Several PLs can work at the same time**, one per domain, on the same living docs: §1a.
- ⟨**The server runner** (a program on the production server) deploys the PL's orders; it decides nothing (§4a).⟩
- **The owner's machine** (a game, an application, the screen): **the PL's session works on it itself, through the
  bridge** of the Claude app — linked folders (read, write), a terminal if one is offered, the screen through computer
  use, the owner validating the access in the PL's conversation. **The local runner**, driven by files
  ([`templates/LOCAL_RUNNER.md`](LOCAL_RUNNER.md) of the package), **is now only the fallback**, when the bridge is not offered: it got stuck
  when the owner was away from their machine. Everything stays under the project folder, never in an application's; **a
  workstream that needs the machine is a debt as long as the owner is not there**. Through the bridge:
  - **before any use of the screen, the software that draws over it is closed** (overlays of a keyboard, of a lighting
    tool, of a driver) — by the terminal if one is offered, otherwise by the owner: with an overlay, the screen tool saw
    only a plain grey and neither clicks nor keys got through;
  - **driving a PC application without a terminal follows a note written once** in the project, which every PL reads
    before a session;
  - **a long job on the PC is armed to finish on its own** (a night of captures, a probe, a render): the bridge cut off
    without warning after a few hours, PC on; it serves to launch the job and to read its logs back, never to keep it
    alive. The PL checks the bridge at the start of each session and tells the owner in one line if it is missing.
- The **mechanical checks** belong to the PL and the dev; the **visual checks** to the owner.

---

## §1a · Several PLs at the same time ⟨several PLs⟩

*An extension (`CORE.md` §6): alone with a PL (mode A), this section does not apply — delete it from the project's
method. The version rule is in §2 (step 6), the baton in §6: every mode carries them.*

*With two, “`git pull` before writing” is enough. With four, decision numbers come out twice, counters drift, versions
are shared out through messages the owner relays (first project, four PLs in parallel).*
*A single PL, independent modules, or linked modules with a coordinator: what applies in each case is in the method
package's [`GUIDE.md`](../GUIDE.md) §2a.* **The number of PL sessions is not asked of the owner**: a session carries a
domain or a series of features, handovers do the rest.

**Six principles**:
1. **One active PL = one domain = a checkpoint of its own.** Nobody writes in someone else's checkpoint.
2. **What is shared is written append-only** (decision log, plan, `workstreams.yaml`): no rewritten summary, no “last
   updated” line, no header version on a shared file — the history is in git.
   **Before pushing `workstreams.yaml`**: it ends with a newline, it reads back as YAML, the addition has not stuck to
   the last line of another domain, and **the board regenerates without stopping** (`make_board.py`) — a value outside
   the list (a misspelt priority) stops it, and blocks it for every domain.
3. **Whatever can be taken only once is taken by a push** (a decision number, a deliverable): a refused push is the
   only atomic operation available.
4. **What can be computed is not written**: totals, the board. After a conflict, regenerate; never merge by hand.
5. **A file that is not append-only has a single holder**: this method, the dev prompt, the living-docs README, the
   method package and the skill belong to **the coordination session** (Opus-Coordination) when there is one; **with no
   coordination (mode B), to the first PL**.
6. **A commit carries only the paths of whoever writes it**, in every shared repository (the living docs, the batches
   repository): `git add` names its paths (its batch's folder, its checkpoint, the files it appends to), never
   `git add -A`, `git add .` nor `git commit -a`; before the push, `git diff --cached --name-status` shows only its
   paths — a `D` or an `M` outside its own stops everything. *(A real case: one commit deleted sixteen files of two
   other domains.)*

**The domains**: ⟨one line per PL — its name (`Opus-PL-<Product>[-<Module>]`, a module only when a product has several
PLs), what it carries, its checkpoint (`<Folder>/CHECKPOINT_<PRODUCT>_<MODULE>.md`); plus the coordinator and its
checkpoint⟩. The living-docs README holds the same table, with each one's resume line;
**`Method/domains.yaml`** (template `templates/domains.yaml` of the package) holds it in the form the checker reads
(check 9): a domain, its PL, its checkpoint, the title of its queue section (§6), its modules. **The coordination has
its line in all three, like a domain**: it has a queue like the others (`Method/CHECKPOINT_METHOD.md`). **The coordinator
keeps the three in step**: a domain opened or closed changes all three. **A renamed queue section changes the domain's
`queue:` line in the same commit, by the PL that renames it** — the only line of the table it touches; an empty `queue:`
is a gap of the domain, which the checker flags.

**Opening a domain**: the owner tells the coordinator what they want to do; the coordinator gives the fixed line of an
existing domain with a free baton, or opens the domain (line here, in the README and in `Method/domains.yaml`, seeded checkpoint, workstreams
attached), then gives each PL's title and line — or starts the session through a scheduled task; it flags the overlaps
(shared versions, common files). A product with several module PLs keeps a **product sheet** (what is common: ritual,
bench, circuit, pitfalls; never the state: the version in production is read in the plan's log, each deliverable's
batch in flight in `workstreams.yaml`), held by the coordinator. The coordinator briefs no product batch; **it briefs and launches the tooling batches of the method and of
the living docs** (`check_living_docs.py`, `make_board.py`, `archive_workstreams.py`, the arbiter and the controller — `Method/ARBITER.md` and
`Method/CONTROLLER.md`, drawn from [`templates/ARBITER.md`](ARBITER.md) and [`templates/CONTROLLER.md`](CONTROLLER.md) of the package).

**Closing a domain**: a finished or dormant domain closes on the owner's decision, between two batches. The coordinator
(in B, the PL that holds the method) marks its checkpoint “closed” (it stays as a reference), removes the domain from
the table in the three places, attaches its open workstreams to a living domain (a `for:` workstream to its PL) and
records the decision. Moving from one mode to another, in either direction: `GUIDE.md` §3b of the package.

**Decision numbers**: before writing an entry, push alone, on `main`, the line
`| **D<n>** | *reserved — <PL>, <date>* | | |` after the last entry. Push refused → `git pull`, next number;
accepted → the entry is written in its place. An entry carries no total: it marks `[execution +1]` or
`[reverse +1]` (§5).

**One deliverable, a single batch in flight** (the deliverable is the code repository the release comes out of; its
version is computed in §2, step 6): the batch in flight carries in `workstreams.yaml` `status: in-flight`, `pl:`
and `deliverable:`, and pushing that entry takes the deliverable (a train of batches keeps it until its validation: §2a). **Taking is checked before and after the push**:
`git pull` just before; no other `in-flight` entry carries this deliverable; push of the take; then the checker (check
8) on the up-to-date repository. Two takes: the one pushed second (the order of the commits of `workstreams.yaml`) gives
its own back — `to-brief`, `waits:` the other — before any dev launch. *(A real case: two PLs took the same repository
four minutes apart; the second merged first, and the other's delivery had to be replayed and its go asked again.)*
**Another batch of the same deliverable is
suspended**, even from another PL: it stays `to-brief` with `waits: <id>`, no brief pushed, no branch, no dev, until the
first one is validated in production and merged (or, for a deliverable published by release, merged after acceptance —
§2, step 6; or abandoned on the owner's decision). **A suspended batch that resumes recomputes its version**, redoes its
base and its expected results. **Study and pre-brief stay free**: the pre-brief (rules, criteria,
texts, no version, no expected results) may be pushed to the batches repository, under `batches/<batch>/PRE_BRIEF.md`; it
becomes the brief when the batch takes the deliverable. A file of another deliverable is declared (`touches:`). A batch
with no release (a probe, a played study, documentation) carries no `deliverable:`.

**A shared resource is taken like a deliverable**: the owner's machine and what it runs for a batch (the local runner,
a game, a driven piece of software) host one batch at a time, whatever its domain. The batch that occupies it carries
`resource: <name>` in its `in-flight` entry; another one waits (`waits: <id>`), study and pre-brief staying free. It is
released when the runner has returned its last report and the PL has accepted it.

**Between PLs**: a report for another domain becomes a workstream of its module, `status: to-brief`, `for: <PL>`;
**after every `pull`, a PL reads the `for:` entries addressed to it**. The owner no longer relays. A generic lesson is a
workstream `module: method`, `for:` the method session. **The arbiter's findings** reach the PLs the same way, as
`for:` workstreams: its GitHub action fails only if the arbiter is down, and **the controller reports on them to the
owner every week** (`CONTROLLER.md` §1, point 9). **A method change that affects an active PL** reaches it by a
ready-to-paste message, handed to the owner, and the coordinator then checks its reply in the repository; a PL whose
baton is free finds it through a `for:` workstream when it resumes.

**The coordination's baton** (§6, “The baton”): it keeps its baton between two pieces of work, because the owner consults
it to reopen a workstream or take a fixed line, and it can stay days without a commit (the arbiter used to flag it as a
forgotten session, wrongly). The baton silence check excludes it; its other checks (checkpoints, size) remain; **it hands
over on the measure of its context (§6), not on silence**.

**The session title**: `<PL name> · <current workstream>`, changed at each workstream; `-2` for a second PL on the same
domain, with its own checkpoint. The session renames itself if it can, otherwise it gives the title to the owner at the
top of its reply.

**A second PL on the same product is temporary**: it serves to empty a long queue. It takes whole groups of workstreams
(§6, “The queue”), **takes no new workstream**, and closes when its queue is empty — handover, domain closed, what is
left goes back to the first. A deliverable having a single batch in flight, **the gain comes from the study and the
pre-brief done during the other's batch**, not from two devs at the same time.

---

## §2 · The cycle of a batch

1. **The decision**, with the owner, recorded in the log at close-out. For structuring work, the spec or the design is
   validated before any execution.
2. **The measurement, then the brief** (§3), and the PL's mock-up if there is one (§3a).
   - **The acceptance expected results are computed at brief time**, in `<Folder>/expected/<version>/` of the
     living-docs repository — never in a repository the dev is to read; **the dev does not read them: that is a rule of its prompt, not a wall**
     (the sub-agent, below). A delivery simulated by the PL can
     be used to compute them: **it is never passed on**. **Only when the batch produces values that acceptance must
     compare** (a calculation, an output file, a format): a screen batch is proven by a screen check, a documentation
     batch by its criteria — no empty expected-results folder.
   - **The PL pushes the brief on the batch branch**: `batch/v<X.Y>`, started from the head of `main` (or, for a fix to a handed-over version, from the head of that batch's branch: step 6), which carries
     only one more commit, `batches/v<X.Y>/BRIEF.md` (and its mock-up). The brief names this base commit **and its branch**. *(A
     deliverable published by release has no release version per batch (except its dev number): `v<X.Y>` then reads
     `<batch name>` in this document,
     §2, step 6.)*
   - **The PL launches the dev**: `Agent` tool, in the background, **the model and effort mode of the brief**, and a
     command in four parts (template: [`DEV_COMMAND.md`](DEV_COMMAND.md)) — who they are and what they execute; the practical
     conditions, which take precedence over the brief; the stops; their final answer. **The standing conditions are in
     the dev prompt** (repositories already attached; clones in `/home/claude/dev_<batch>/`, never at the paths of the
     PL's copies; push to the batch's branches only; no process left running in the background): **the command only
     repeats what changes from one batch to the next**. While the dev works, **the PL does not touch the paths it
     occupies**. **The dev talks only to the PL.** **The sub-agent inherits the PL's repositories and disk**: what it does not read — the expected results, the orders
     repository (§4a), the PL's copies — is **a rule of its prompt, not a wall**.
   - **The dev pushes their branch at every step** (clone, build, check, delivery): the death of the PL's session — usage
     limit, crash, handover — must not take the sub-agent's work with it; a new session resumes it from the branch.
   - **Fallback**: if the PL cannot launch a sub-agent, they give the owner a line to paste word for word, with above
     it “**⟨model⟩ · ⟨effort⟩ · new conversation**” (those of the brief); the dev prompt then tells the dev to tell the
     owner only, in one sentence, when it stops or delivers.
   - **Safeguard**: a sub-agent consumes the credit of the PL's session; the handover is always measured.
   - ⟨**extension: external dev** (`CORE.md` §6) — a runner that is not a Claude sub-agent (another AI tool, a
     person): **the owner triggers it**, the PL neither launches nor relaunches it; it talks to the PL only through what
     it pushes, and the owner makes the link. The PL accepts it cold and notes its attribution line (the model check at
     the baton does not apply to it). **The batch has two parts**: the internal dev delivers first, the PL accepts, then
     pushes `BRIEF_EXT.md` on the same branch (the starting commit, the interface between the parts); the runner's files
     carry the suffix `_EXT`; one version, one final acceptance. Its prompt:
     [`templates/EXTERNAL_DEV_PROMPT.md`](EXTERNAL_DEV_PROMPT.md), written from the real project — **a prompt drawn from
     the package's public copy is aligned before use**: the publication changes names and paths. **The trust perimeter is
     named per actor**: a runner authorized by a third party (an employer, on its data) does not make the repository
     worthy of that authorization; what one actor may see never goes through an actor that may not — the repository,
     read by Claude, is one —, and a measure made on that data is reported in numbers only. **The test bench runs only
     under ⟨Linux⟩**: a runner that cannot replay it tests at the same versions in a separate environment, or each gap
     costs a round trip through the owner.⟩
3. **A dev stop**: the dev pushes their branch and the reason (`STOP_<n>.md`). The PL reads it in the repository,
   pushes `ADDENDUM_<n>.md` on the same branch and relaunches the dev **by message** (the same sub-agent if it can be
   reached, otherwise a new one, which also reads the previous stops and reports). **An addendum never reopens a batch
   handed over to the owner** (step 6).
   - **A mock-up requested from the dev goes through a stop**: it renders, pushes the images and
     `batches/v<X.Y>/MOCKUP_<n>.md` (one line per image, the fingerprint of the rendered code) to the brief's branch, and
     stops. **The PL looks at the images, shows them to the owner, then relaunches the same sub-agent by message with the
     owner's verdict, word for word.** A requested change that stays within the brief makes a new round
     (`MOCKUP_<n+1>.md`); a change that would touch what the brief says is immovable goes back through the brief.
     Once validated, the mock-up fixes the code's fingerprint: the dev touches it no more, not a line. *(The dev prompt
     still told the dev to show the mock-up to the owner: every launch had to correct it by hand.)*
4. **The delivery**: the delivery commit, then `DEV_REPORT.md` in a separate commit.
5. **The acceptance** (§4), then the verdict to the owner, with the prediction for production, and **the deliverable
   handed over as is**, under its exact name, with its sha256 — ⟨with a server runner: **deployed by an order** (§4a),
   the hand-over becoming the fallback⟩.
6. **One delivery = one new number, and the version.** What is handed over or deployed carries a number never taken. A
   fix or trial feedback after a hand-over makes **a batch of the next version**, which keeps the deliverable (the code
   repository the release comes out of), on its own branch **started from the handed-over batch's branch** (the brief
   names it as its base), in the same dev session if it is still open ⟨; the `release` script gives the next version
   there, with no typed number. **The only case of forcing**: the owner abandons the handed-over version, the next batch
   starts from `main` and its brief writes `release --set <version>` at the value of the rule below; the dev uses `--set`
   only if it is written in the brief, with its value⟩. **An addendum under the same version only serves while nothing
   has been handed over or deployed**: lifting a stop, correcting a gap found at acceptance.
   **Nobody decides a number in advance**: no checkpoint, workstream, study or message announces “such version for such
   batch”. **The deliverable and its version — two regimes, depending on the deliverable**:
   - **deployed per batch** (an application in production, its agent, the deployer): the version is computed when the
     batch takes the deliverable, before its branch: **the highest version carried by a batch branch (`batch/…`) or by an
     entry of `workstreams.yaml`, open or archived, handed over or refused, plus one** (the plan's version log is written
     only at close: it does not see a refused batch), never “the version of `main` plus one” — a version handed over then
     refused is not merged, `main` is still at the previous one, and giving it again would make two deliveries under one
     number. **Computed by the rule, announced in the brief**: it is then written in `version:` of the in-flight entry and
     in the brief. **Check 4** of `check_living_docs.py` verifies it for the batch in flight (its version is above every
     other version of its deliverable, archives included); check 7 only verifies that the log and the workstreams agree;
   - **released** (a tool downloaded as a package): **the batch carries no release version** (no number in the brief);
     **its branch is `batch/<batch name>`** (and its folder `batches/<batch name>/`) instead of `batch/v<X.Y>`; it
     completes the “Unreleased” section of the `CHANGELOG` (and the files to download, if there are any) — that is the
     entry gate P8 of the dev prompt checks — and **frees the deliverable at its merge, after acceptance**. ⟨Served before
     the release (deployed on a server by an order), the batch carries **the dev number** `<PREFIX>-V<x.y.z>+<n>`: the
     last release, and `n` the highest value already taken since it, plus one, computed when the batch takes the
     deliverable and written in `version:`; `n` restarts at 1 after each release and presumes nothing of the next
     number; it shows on the server, never in a published release.⟩ **The release is made at the owner's request, by the
     repository's action** (template `templates/code-repo/` of the package: `.github/workflows/release.yml` and
     `tools/release.py`) — a session can neither set a tag nor create a release, it can push a branch: the PL fixes the
     number by the `CHANGELOG` rule, renames the section, rebuilds the packages in one pass, prepares the tag, the commit,
     the notes and the files, and ends their hand-over with the line `go release <TAG> <short commit>` ⟨with a server
     runner: `, and deploy it`⟩, in a code block. **On that line only** (a “yes” or an order's go do not count), they push
     `release/<TAG>`; the action checks then publishes, with the files attached (its checks: at the top of the script);
     the PL reads its result and gives it to the owner. `release/trial-<name>` replays the checks without creating
     anything, with no go. A repository without this action gets it first through a short batch. A published release is
     neither modified nor deleted from a session. ⟨**The server follows each release, in the same go line**: the action
     green, the PL sets the deployment order of the release's commit; a release whose action fails is not deployed.⟩ For
     this regime, validation in production is that release; whatever depends on a release (data dropped on a server)
     waits for the release. **The batch that produces such derived data records it in “Unreleased”, under “To drop after the
     release: <what, from where, to where>”** (template `code-repo/CHANGELOG.md`), and **the release ends with those
     drops**, in the same move: whoever makes the release makes the drops.

   *Why two regimes*: “the version is computed when the batch takes the deliverable” holds for what is deployed at every
   batch. For a suite downloaded by release, a release per batch is noise for those who download it, and brings them
   nothing: the batches are grouped into a release the owner asks for.

   **The `CHANGELOG` and the version grid are common to every published deliverable** (template
   `templates/code-repo/CHANGELOG.md`): the header states the rule — the tag `<PREFIX>-V<major>.<minor>.<patch>` (the
   prefix in capital letters only, which check 4 and the action read), each
   version a release, and what each number means for the user (major: a redesign, or a file format that breaks; minor: a
   new tool, screen or function, or a change visible everywhere; patch: corrections); **under “Unreleased”, the entries
   are set directly, never under a batch title nor a dev number** (a suite of several tools may sort them by tool); **they
   are written for the user**: a bold title, the result in one or two bullets, never a path nor the jargon of batches;
   “nothing visible changes” when that is the case; a “known issue” when one remains. **The notes of a release end with
   the “Version numbers” paragraph**, the `CHANGELOG` header word for word, which the action checks: the release page
   reads on its own.
7. **Validation in production by the owner**, then **the merge**: `git push origin batch/v<X.Y>:main` as a
   fast-forward, never `--force`; finally **the close-out** (§6), once per batch. *(For a deliverable published by
   release, there is neither a release version (except the dev number) nor a validation in production per batch: the merge happens after acceptance, and
   the release at the owner's request — step 6.)*

---

## §2a · The train of batches and the quick batch

*Once batches are well briefed, what slows a project down is the owner's wait between two batches, then the number of
round trips inside a batch. The train fixes the first; the quick batch and the size of a batch fix the second.*

- **The train of batches**: several small batches of one deliverable that the owner validates in a single decision. The
  dev chains them, each started from the delivery of the previous one (its branch, not `main`); deployment and
  validation come at the end. The owner is no longer the bottleneck between two batches.
  - **Three batches at most, each on one subject, two at most**: a train batch carrying four stops halfway and is
    resumed twice; it is cut in two.
  - **The statuses**: the current batch is `in-flight`, those waiting for the train's validation are `delivered`, all
    with `train: <train name>`; the deliverable stays taken until the train is validated (`check_living_docs.py`,
    check 8).
  - **Each batch is accepted as usual** (§4) and ⟨deployed at once, under a single go from the owner for the whole
    train, pasted once at the start, which names the deliverable and the train⟩.
  - **The full suite runs once per train**, at the last batch, and before each release (§2b).
  - **Small neighbouring fixes leave as a train** when the owner validates them at once.
- **The quick batch**: a text, a rule, a word to change — under 100 lines outside tests, no new screen. It is briefed
  short, and:
  - **the brief says, on a line of its own, what the batch runs of the suite**: “Full suite: no (batch N of the
    train)”, “yes (last batch of the train, or release)”, or “CI of the delivered commit” where the CI runs it (§2b).
    Requiring the full suite of a batch that is not the last of the train is a briefing mistake;
  - **it carries only the request**: a side issue seen on the way (a flaky test, a check) goes to its workstream, never
    into the batch.
- **Brief what exists after reading it**: a brief that asks to move, remove or change something that exists cites it
  from the code read at its base commit (file, function, line), never from memory. Otherwise the dev stops on a gap the
  PL would have seen in ten seconds.
- **The cost of a batch is its number of cycles**: each stop or addendum restarts the dev, the tests and the CI. The
  levers, in order: one subject per batch; a validated mock-up that also settles the edge cases (a corner geometry, a
  text that is too long, a narrow screen); fast tests (§2b).

## §2b · The tests, the full suite and the CI

*The test suite protects what works; it costs time at every batch. These rules keep the protection and give the time
back.*

1. **The full suite runs once per train, and before each release**: never at each batch of a train. During the dev,
   and for a stop, only the tests of the tool or module touched. ⟨A deliverable deployed to production at each batch
   (an application whose every batch goes to its users) keeps its full suite at each batch.⟩ An addendum that only
   changes tests replays only the changed test files.
2. **Where a CI (a GitHub action) runs the whole suite, it is the train's full suite**: nobody replays it in the
   session. The dev pushes the delivery without `[skip ci]` and does not wait for it.
   - **At acceptance, the PL reads the CI run of the delivered commit** (`gh run list --commit <sha>`): green, it
     accepts; in progress, it waits (a local wake-up, never a scheduled task of the account); red, it does not accept
     and pushes an addendum. An infrastructure failure (installation, machine) is re-run once; a second counts as red.
   - **Before a release**, a commit that has not had its run gets one (`gh workflow run`).
   - **The CI counts only if it runs the whole test folder**, at the repository's pinned versions, with the data it
     needs. Private data for the CI of a public repository goes through **a read-only token stored as a secret** of the
     repository (the owner creates it): an outside contribution does not see it.
   - **It cancels its run in progress on the same branch when a new push arrives** (`concurrency:` by `github.ref`,
     `cancel-in-progress: true`): an addendum does not leave an outdated suite holding machines.
   - **It is split into parts** (a matrix of two or three jobs) once it exceeds a quarter of an hour; each part runs
     its tests in parallel (`pytest-xdist`, `--dist loadfile`).
3. **Where the CI runs, a train batch runs locally only its new tests, the tests it adapts and the repository's
   consistency test** — the brief names them. The rest goes to the CI, which runs anyway at each push of a batch branch.
   At the acceptance of a batch that is not the last, the PL reads the run if it has finished, without waiting for it;
   a red outside the batch's list stops the train and goes into an addendum before the next batch. The last batch waits
   for its green run.
4. **The suite's duration is measured**: the report that runs it gives its duration and the ten slowest tests
   (`--durations=10`). Beyond the threshold written in the domain's checkpoint (30 min by default), the PL opens **a
   bench batch** — which does not change the product:
   - **waits on a condition, never of fixed length** (wait for an element to appear or a value to change, not “sleep
     two seconds”);
   - **a test opens what it tests** (the tool's file), not the whole application, unless it is about the application;
   - **the tests in parallel**, after checking that they share nothing outside their temporary folders;
   - a domain without a CI creates one first.
5. **No test freezes a fact of the batch**: neither the dev number, nor the position of an entry in the `CHANGELOG`,
   nor the fingerprint of a living file. A single consistency test per repository reads them; the batch's text is
   checked at acceptance against its expected result. The brief finds the tests touched by searching (`grep` of what
   the batch changes), not by running them.
6. **A budget of browser tests per batch**: the suite keeps only what protects a lasting rule, on two window sizes at
   most; the batch's other criteria live in its bench, in the batches repository.

---

## §3 · The brief, the dev command

**It carries** (template: [`BRIEF.md`](BRIEF.md)):
- the dev's **model**, **effort mode** and **session**;
- the owner's decisions and the rules;
- **what does not move**, and the **exact list of files** the batch is allowed to touch;
- the criteria and the prediction of the gates, **as deltas against the base measured cold**;
- the `CHANGELOG` text, word for word;
- the stops specific to the batch;
- the base commit and the pieces it pushes with it — nothing to upload; **with no repository**, the exact list of the
  files to upload, and an execution report as a named `.md`, never pasted as text into the chat.

**A batch that creates a new screen, module or function is launched only after the owner has validated the concept**:
what the user does there, what they see, what is out of the batch — a few lines, which the brief cites. The creative
detail stays with the PL. *(A real case: a new module launched without a validated concept cost ten addenda.)*

**It is self-contained**: with the dev prompt, it is sufficient. It cites neither a previous brief nor the brief
template.

**The effort mode**: by default, the one in the table of §6; High for a migration, a deep pass, several screens, a new
screen with its routes, a calculation engine, cascading steps; Low for a one-line fix. **A low-complexity batch** — a
one-line fix, a label, a value; the complexity is the batch's, never an effort — is briefed with **the short form** of
the brief template (one page at most), which carries a real effort, and passes only **the gates of a low-complexity
batch** (dev prompt §4); the other gates, only if its brief names them.

**Measure first**:
- **On the verified real state**, never on the assumed execution of a previous batch. When specs have piled up,
  consolidate them into a single brief.
- **On real data when there is some**: a read-only probe, proven on the test bench, run in production (by the owner,
  as a shell script to drop in), whose output comes back to the PL. The measurement often shifts the batch.
- **Before calling a table, a file or a field by what it contains, read every place that writes to it.**
- **A setting that changes a non-deterministic behavior** (a language model, a rendering) **is measured before it is
  briefed**, through a throwaway PL script.

**Look for what the change breaks**:
- **Before ordering a change of value, contract or formula, search the tests and the test bench for the values it
  changes**, not only the symbols it touches. Adding a read or a write to an existing route changes its contract.
- **Before creating a table, a column, a route or a file, look for the one that already plays that role.**
- **A service added to a local application opens no second port**: a module in the same process, behind the existing
  door. *(A real case: a prompt planned an HTTP service on another port, with no token, readable by any program on the
  machine.)*
- **Run the triggered debts against the batch's file list**: a file the batch touches can settle a debt along the
  way.

**Write the criteria**:
- **Before writing a criterion, run it on the existing code.**
- **As deltas against the base**, never as absolute values; **measured on the delivered archive**, never on the
  working directory.
- **A textual counting criterion states whether it counts comments.**
- **A prediction is computed under the brief's rules**, not under an ideal reading.
- **A calculation prediction is a replay**: the engine replayed on the base, each rule applied alone then all
  together, the expected output and its sha256; the dev finds the same output.
- **A duplicated rule is held by an equivalence criterion**: the copy compared with the original on all the test
  bench's cases.
- **A rendering fingerprint names its conditions** (locale, size, theme).
- **A color or contrast rule is measured on all themes** before being ordered.
- **A label is measured at the narrowest width that carries it**; an overflow, at both ends of each breakpoint.
- **A brief that makes an unnamed API a stop names all those its own format requires.**

**The proofs and the dev**:
- **No pixel criterion against the base**, except to prove that a refactor is neutral (§3a). Against the PL's
  mock-up, yes.
- **Images only if the visual is worth seeing before production**: three to six, designated by name; otherwise
  the owner validates in production. **A placed piece** (photo, stamp, badge) **is shown in crops at scale 1**,
  never in a reduced page. These images are rendered by the dev, through a stop (§2, step 3).
- **Functional proof goes through the tests**; a purely screen batch is proven by a screen check (presence, absence,
  DOM texts and counts), with no capture reviewed by the dev.
- **No over-engineering**: no test beyond what proves the batch; tooling does not eat the batch's budget.
- **The design docs live in the living-docs repository** (`<Folder>/Design/`), not in the project: a screen brief names
  those that apply and their sections; the dev reads them before coding, read-only (the dev prompt makes it the
  exception the brief names); acceptance checks the screen against them. **A batch that changes an interface rule
  updates the doc in the same batch**: otherwise it lies to the next batch.
- **Each product with an interface keeps its living interface charter**, `<Folder>/Design/CHARTE_UI.md`: the validated
  charter, the table of common functions (place, form, label, behaviour, module by module) and the lexicon of the
  arbitrated terms. **A screen batch cites in the brief the lines it touches; acceptance checks them; a batch that
  changes one updates it**; a new function takes the form of the existing common function, or is added to the table; a
  departure from the charter is decided with the owner before the batch. Audit reports stay the frozen trace, the charter
  is the reference. *(A real case: a charter that lived only in frozen audit reports; from one batch to the next, the
  tools of a same suite drifted apart.)*
- **A case the design excludes is neither conceived, coded nor tested**: the brief cites the exclusion rules; a review
  finding that holds only for an excluded case is classed without correction, reason cited.

---

## §3a · The PL's mock-up, through the real code, before launch

*The PL writes throwaway code in it, never that of the deliverable.*

- **For a new screen**, you start from a copy of the base, graft on the view, its script and its CSS, and render it
  through the real code, on data set by a **test bench state file**.
- **For a touch-up of static files** (CSS, template), the copy directly carries the batch's files; the brief then
  requires the dev **to take them as they are**, checked by their sha256.
- **What the mock-up fixes goes into the brief character for character.**
- **A refactor that must be neutral is proven at brief time**: the PL renders on their copy the touched screens
  against the base, pixel-identical; the dev replays the same instruments. The instrument **masks everything that
  carries the version**.
- **Reference images are taken on the mock-up**, not on the base, when the base carries a defect that changes the
  rendering; **a control rendering injects only the expected cause**, to separate the effect from the noise.
- **A row being edited preselects the neutral value**, never a named computed value.
- **The concept is validated before the mock-up** (§3). **The owner validates the mock-up before launch.** When they reopen a discarded option after seeing it, **redo it
  rather than defend it**.

---

## §4 · Acceptance, cold

**Prerequisites**: ⟨the repositories cloned, the base extracted by `git archive` from `main`, the test bench copied,
the dependencies installed under the right version, the services started in the command that uses them⟩.

**The steps**:
1. **The expected results**, computed at brief time in `<Folder>/expected/<version>/`, when the batch has some (§2).
   **They are never copied from the dev report.** Only an unpredictable value is taken from their account, then recomputed.
2. **The delivery archive**: `git archive` of the delivery commit named by the report. **It is the deliverable**: the
   one measured is the one the owner deploys.
3. **The batch's gates, replayed** (those of a low-complexity batch: §3) on the unpacked archive: ⟨the test bench ritual, the common measurement, tests, lint,
   syntax check on the output actually produced — not only on the sources⟩.
4. **The diff, read against the brief's rules**: each rule is found in the code; **nothing outside the authorized
   files**; outside the code, nothing moves except `batches/v<X.Y>/`.
   - **The independent review**, for a batch of medium or high complexity, or that adds a dependency: a new
     sub-agent, **of a different model than the dev**, reads the diff against a short list — security, dependencies,
     readability, missing tests — and returns **findings, not a grade**. The PL settles them at acceptance: an addendum
     (nothing has been handed over yet; a fix is a following batch, only after a hand-over), or a line of reasoning in the
     decision log. **A new dependency is an entry in the decision log**, and its
     lock file is in the brief's list of authorized files.
5. ⟨**The migration**, if there is one: up, down, up again from a base seeded at the previous head.⟩
6. **The rendering, looked at by the PL themselves**: the dev reviews no capture, so nobody else sees the screen
   before the owner. What the criteria do not measure can only be seen there. With a mock-up: pixel comparison.
7. **The deliverable handed to the owner as is**: under its exact name, with its sha256 in the verdict. A single file
   to deploy (an HTML page) is handed over **outside a zip**. ⟨With a server runner: the archive is still produced and
   kept; **the order names the accepted commit** (and the sha256 for a static file); the hand-over becomes the fallback
   (§4a).⟩
8. **The verdict**: compliant, or an addendum to the batch (nothing has been handed over yet); the fix, a batch of the
   next version, only comes after a hand-over. **A justified dev stop is never a reproach**: execution is
   often right against the brief.

---

## §4a · Deployment ⟨optional: project with a production server and a server runner⟩

*No production server administered by the owner: delete this section; the deliverable is handed over (§4, step 7). The
guide and the reference implementation: [`templates/SERVER_RUNNER.md`](SERVER_RUNNER.md) and `templates/server-runner/` of the package.*

**The principle**: a deterministic program on the server (⟨its name in this project⟩) pulls the orders from the orders
repository every minute, runs only a whitelist of actions and pushes its report there. **No AI in the deployment
path**; an agent on a production server, if there is one, is bounded (no secrets, no database writes, no root).

**The circuit, after an acceptance with no gap**:
1. **An application that has users**: the PL asks the owner for **a “go”**, **as one complete line, in a code block, in
   the very answer that says the batch is ready to deploy** — never a question first (“shall we deploy?”), then the
   line: the owner makes a single move, pasting. The line names **the action, the target (the version or the component)
   and the commit**, **with no order identifier** (“go deployment v<X.Y> <commit>”); the PL quotes it in the order's
   `go` field. A deliverable published by release: the line `go release <TAG> <short commit>, and deploy it` is also the
   go of the deployment order of the release's commit (§2, step 6). **A go covers a single written order**: a correction, a rollback or another commit needs another.
   **Why a go**: the session's safeguard judges every write to the orders repository on what the owner wrote in the
   conversation, not on the method; any order it refuses waits for a line from the owner that names it, **never a
   workaround**. **Static files with instant rollback** (a self-contained HTML page): direct deployment, no go.
2. **The identifier** `YYYY-MM-DD-NN` is **the next one in the repository, read just before the write** (after the go,
   which does not name it) and **taken by the write**: a refused push or a file already there stops the command → read
   again, next number, **with no new go**; the PL gives it to the owner with the report. *(A real case: two numbers
   taken by other PLs between the line and the go cost three gos for one deployment.)* **An order is never written onto
   a file that exists** and **is never written through the API** (the sessions' proxy refuses every write through the
   API): **it is set by the package's common script, `poser_ordre.sh`** (`templates/server-runner/`), never by a command
   written by hand — the JSON prepared with `"id": "@ID@"`, `ATTRIBUTION='<the session's attribution lines>' sh
   poser_ordre.sh <order.json>`. It makes the disposable clone and erases it, takes the next number, refuses to
   overwrite, commits only **one line `A ordres/<id>.json`**, resumes at the next number on a refused push (three
   tries); its exit code gives the result. An order is never rewritten: to correct, a new order. *(Real cases: two orders
   of other sessions overwritten by commands written by hand — a `cat >`, then a `test ! -e` under `set -e` that stopped
   nothing.)*
3. They read `resultats/<id>.md` with **the package's bounded wait**, `attendre_compte_rendu.sh <id> [delay]`
   (`templates/server-runner/`), whose exit code gives the status — never an endless loop, **never a loop written by
   hand** *(a real case: a home-made loop ended on a false test and displayed “Exit code 1” on a successful order)*.
4. They tell the owner the version served, the health, the backup taken, the counts before and after; the owner
   validates on screen with the line the PL hands them ready, in a code block, with the report: `validated, close the
   batch`; on that line, **in the same turn**, the merge into `main` (§2, step 7) and the close-out (§6).
5. **Rollback**: `revenir` — on go for the application, refused after a migration; without go for a static file.
   **File operations**: action `fichiers`, within the zones declared on the server; emptying the trash on go.
6. **A failed report**: the PL says so, with the backup's name; a stopped queue only reopens on the owner's decision.
   **Never a database restore by the server runner**: manual procedure ⟨where it is written⟩.

**The fallback**: the server runner down, the deliverable is handed to the owner as is (§4, step 7) and the manual
procedure applies. **The dev never reads or writes the orders repository, and it shares the PL's disk: the orders repository is attached
with no durable clone** (the PL reads it through GitHub's API and writes it through the disposable clone of step 2),
nothing is played while a dev runs.
The program, its installer and its agent, if any, stay outside the circuit of product batches: they change only through
a tooling batch.

**How data gets onto the server** (the orders repository is also the **file-exchange bridge**):
- **Produced in a session** (a package of rendered pages, tiles): **to come** — the route through the orders repository
  (`transfers/<domain>/<edition>/`, then a `fichiers` order) is described in `SERVER_RUNNER.md` §3 point 9, but **the
  reference implementation does not yet have the private source of `telecharger` that it requires** (§13): the route
  cannot be played yet.
- **Produced on the owner's PC** (captures, large backgrounds): `rsync` into `entree/` (`SERVER_RUNNER.md` §4), then a
  `fichiers` order.
- **Published elsewhere** (a release, a known public repository, an authorized host): `telecharger`, as for any file.
- **Never the history of a public code repository**: every edition would stay there forever and weigh down every clone.

⟨What is specific to the project: the actions in service, the static files and the zones, the counted tables, the
manual procedure, the date it went into service.⟩

---

## §5 · What is unforgiving

- **Nothing is believed, everything is measured**, on the archive unpacked cold. The gates are read as deltas.
- **The dev pushes only their batch's branch**: never `main`, never a tag, never `--force` (dev prompt §5).
- **A push refused by the session's environment is a stop**, never a workaround (another path, another tool, another
  repository). **Towards a public repository, commits carry only the `Co-Authored-By` line**, without a session link.
- **No secret nor production data in a repository** (`3_GITHUB.md` §7 of the package); **nothing is deleted without
  the owner's agreement** (§6).
- **The version**: computed by the rule of §2 (step 6), announced in the brief ⟨; the `release` script on the dev side
  gives it with no typed number, in step with that rule⟩. A batch that does not change the code (method, test
  bench) takes no version, nor does a batch of a deliverable published by release (except its dev number: §2, step 6). **No version change without the
  owner's explicit agreement**, unless a rule written in this project says otherwise — the rule of §2 (step 6) is one.
- ⟨The project's invariants: a file, a module or a fingerprint that only move on the owner's written authorization
  carried by the brief.⟩
- **Produced texts remain gender-neutral**: never presume a person's gender from a pseudonym.
- ⟨With a server runner: never an application order without the owner's go naming the action; never an action
  outside the whitelist; an order is never rewritten; neither secret nor production data in an order or in the orders
  repository; the data invariants (`SERVER_RUNNER.md` §8).⟩
- ⟨Public code: the dev prompt and `batches/` in the private batches repository, never in the public one; zero
  private reference in the pushed diff (first name, profile, method, decision log) — a pushed file stays in the
  public history. **What surrounds the tree is public too**: commit messages, branch and tag names, release notes,
  action logs ([`3_GITHUB.md`](../3_GITHUB.md) §6 B).⟩
- **The “execution is right” count** is kept in the decision log: each justified stop or report from the dev is
  added to it. A PL defect seen in production opens the reverse count.

---

## §6 · Close-out and the documents

**At each closed batch, once**:
- **the line of the plan's version log** (`PLAN.md` §11) — **the batch's facts are written there, and there only**:
  the version (or, for a deliverable published by release, which takes no release version, the batch's name and its dev
  number if it has one), the date, the dev
  (model, effort), the duration, the stops, the acceptance, the fingerprint, the validation; elsewhere, they are cited.
  A batch of a deliverable published by release completes the “Unreleased” section of the `CHANGELOG` and frees the
  deliverable at its merge, after acceptance (§2, step 6); the `CHANGELOG` says what changes for the user, a different content;
- the decision log: the decision, and “what the batch teaches” when there is a lesson; **the entry names the batch, cited
  in the version log**, without repeating its dev, duration, stops or fingerprint; the “execution is right” count stays
  there (§5);
- `workstreams.yaml` — the `done:` field of the closed entry fits on one line, the date and the version, without the
  detail —, ⟨with the published board: **then the board's page and data file regenerated**; they are republished at
  the handover (below)⟩;
- **a commit “Batch v<X.Y> closed”** in the living-docs repository, whose message carries the line **`Context: <N>
  tokens, of which <F> of fixed load`** (the measure by two readings, “The handover” below) ⟨, then **the mirror in the project**, if there is one⟩;
- **the plan, re-read** when the batch changes the product: the PL re-reads the plan's body (the product, the modules,
  the phases) against the real state, and says so in §0 of the checkpoint — in mode A it is the only guard against a
  plan that describes a vanished product (“The handover” below);
- **§0 of the domain's checkpoint**, refreshed (the state only), **its queue re-read against `workstreams.yaml`**
  (below): the handover only rewrites a state already up to date, at the moment when the context is heaviest.

Two batches accepted the same day can be closed together.

**The living docs**:
- live in the living-docs repository (with no repository, in the project files) **under stable names**; the version
  is in the header **of the files a single PL writes only** (the method, the dev prompt, a checkpoint) ⟨; a multi-hand file, such as
  the decision log, carries none: §1a⟩, the history in git;
- are modified by targeted replacements, or replaced in full while removing what is obsolete — by the PL themselves,
  once per batch: they never ask the owner to upload them;
- **stay short**, under caps (below): when one grows long again, what no longer lives goes into a **new archive**
  (`<Folder>/Archives/<NAME>_ARCHIVE_<range>.md`), frozen, never rewritten; for `workstreams.yaml`, the archiving is automatic
  (below) and `search` finds an entry;
- ⟨**the mirror in the project**, an extension — the day a conversation without a clone must read the living docs: the
  project carries a **reduced** copy — the product sheet and the checkpoints, copied at close-out if they changed, by
  `project_write` with `local_path` from the clone, **never from the text served by the project tool**, and **first read
  at the same path** (`project_read`): the tool refuses to replace a document the conversation has not read; a reading
  that says it read only part is not rewritten, the PL tells the owner. **The method, the
  decision logs and the design docs are not copied there: they are read in the repository.** Without the mirror, the PL
  reads their clone.⟩

**The method's figures — this table is their only source**; everywhere else, the package points to it (“the cap in the
method §6”), and a CI test checks it. The scripts' code keeps its default values, which are the same. ⟨A project that
changes one changes it here.⟩

| figure | value | what it governs |
|---|---|---|
| handover thresholds | **fixed load + 300,000** tokens to warn, **fixed load + 400,000** at the latest to recommend the handover | the handover (below); the fixed load is measured at the first turn; they assume a window of about 1 M tokens; a relaunch costs ~180,000 tokens of fixed load and readings |
| cap of a checkpoint | **10 KB** (10,240 bytes) | check 10 (`--checkpoint-cap`) |
| cap of a workstream entry | **1.5 KB** (1,536 bytes) | check 12 (`--workstream-cap`) |
| cap of a decision log entry | **800 characters** | check 12 (`--log-cap`, from `--log-from`) |
| cut of the decision log | **in slices of fifty numbers**, beyond **~150 KB** | |
| archiving delay of an accepted workstream | **seven days** | `archive_workstreams.py`, without `--delay` |
| default model and effort of the dev | **Sonnet · Medium** | Opus for ⟨…⟩ (§1); High or Low (§3) |
| silence of a baton | **24 hours** without a commit from the session | the arbiter's information (`ARBITER.md` §1, point 4), never a workstream; the same default value in `arbiter.py`; it is also the window of the check on the sessions' model (“The baton”) |
| controller findings | **five findings** at most per Monday | `CONTROLLER.md` §1, point 4 |
| the controller's reading of the decision log | **fourteen days** of entries | `CONTROLLER.md` §1, point 2 |

**The caps** — *every PL re-reads everything at every resume, and the messages between PLs piled up in the entries: on the
first project, a workstreams file went from 95 to 146 KB in one day, a decision log reached 206 KB, a checkpoint 47 KB*:
- **a workstream entry fits under its cap**: the state, the decision, the next move; a long exchange goes to the batch
  folder or into a domain note, the entry only keeps the summary and the path;
- **a decision log entry fits under its own**; **check 12** of `check_living_docs.py --domains` measures these two caps
  (adjustable with `--workstream-cap` and `--log-cap`; the log only from `--log-from`, old entries are not rewritten);
  the arbiter, if there is one, turns it into **one workstream per domain**, without filing a new one when its message
  already exists;
- **an accepted workstream leaves for the archive after the delay in the table** (below);
- **the decision log is cut into slices** beyond its cut size: one frozen archive per slice
  (`<Folder>/Archives/DECISION_LOG_ARCHIVE_D<a>_to_D<b>.md`), and the “execution is right” counts are carried over into a base at
  the cut (§1a of the log);
- **a checkpoint fits under its cap**: the fixed line, the baton, the state, the queue, what is needed to
  resume; the history goes to a domain archive (`<Folder>/Archives/CHECKPOINT_<DOMAIN>_ARCHIVE_<date>.md`). **Check 10**
  of `check_living_docs.py --domains` flags it (cap adjustable with `--checkpoint-cap`); the arbiter, if there is one,
  turns it into **one workstream per domain**, without filing a new one when its message already exists; without an
  arbiter, the coordinator runs the checker at their close-out.

**Accepted workstreams — the archiving**:
- at close-out, the entry goes to `status: accepted`, then **is no longer touched by hand**: the line
  `accepted-on: <date>` is set by `archive_workstreams.py` (it is neither written nor corrected by hand), and removed by
  it from a reopened entry;
- an entry accepted for the delay in the table moves out to `<Folder>/Archives/WORKSTREAMS_<YYYY-MM>.yaml` (the month of the run;
  things are only appended to it, frozen at the end of the month); the script checks that nothing is lost before
  writing;
- **who archives**: the arbiter, if there is one, at every run (`Method/ARBITER.md`); **without an arbiter**, the
  PL or the coordinator runs, at their close-out,
  `python3 -B <Folder>/archive_workstreams.py archive --workstreams <Folder>/workstreams.yaml --archives <Folder>/Archives`
  (without `--delay`: its default is the delay in the table), then ⟨regenerates the board and⟩ commits;
- **an archived id is not reused**;
- the checker is run with `--archives <Folder>/Archives`: an id both living and archived is a gap, and the last version
  of the log is also looked for in the archives.

**A checkpoint's queue — registered workstreams only**:
- **Every upcoming or to-brief subject, every debt or idea kept, first has its entry in `workstreams.yaml`**
  (`status: upcoming`, `to-brief` or `debt`), and **the checkpoint cites it by its id, between backticks**. The owner
  only reads the workstreams (`workstreams.yaml`, ⟨or, with the published board, its page `workstreams.html`⟩): a subject that lives only in a checkpoint exists neither for them, nor for
  the other PLs, nor for the arbiter — it gets lost, or it is still announced when it is finished.
- **At every resume and every handover**, the PL re-reads their queue against `workstreams.yaml`: they **register what
  is missing** (then cite it) and **remove from the queue what is closed** (accepted or archived) — a closed workstream
  is no longer announced.
- **Every checkpoint has its `## §<n> · The queue` section, which carries the list itself** — never a pointer
  (“everything is in §0”), which the check cannot read: two domains escaped it, one through a section that only carried
  a pointer, the other for want of declaring one. **The title is stable**: the exact start of that title is what `queue:`
  carries in the domain table (`Method/domains.yaml`, kept by the coordinator in step with the table of §1a); **a PL that
  renames this title changes, in the same commit, the `queue:` line of its domain**; an empty `queue:` is a gap of the
  domain.
- **Workstreams are grouped into batches**: a `group:` field in `workstreams.yaml` brings together those done in a
  single batch (or in series, if the group says so); **a PL who briefs a workstream of a group takes the whole group**, or
  tells the owner why they split it.
- **Who checks**: check 9 of `check_living_docs.py --domains Method/domains.yaml` reports the queue that cites a closed
  workstream, every open workstream of the domain that **the queue section** does not cite (9c only looks at that
  section: a citation elsewhere in the checkpoint is not enough), and a domain with no declared queue section; the
  arbiter, if there is one, runs it every day (`Method/ARBITER.md`) and **the controller** (`Method/CONTROLLER.md`),
  every Monday, judges what the checker does not measure: contradiction, omission, duplication, useless history;
  **without them**, the coordinator runs the checker with `--domains` at their close-out.

**The baton**: each checkpoint carries at the top `Session active: <short id>, since <time>` (or “none — free since
<time>”). **The short id is the last eight characters of the session's identifier**, the one in the session attribution
line of its commits: it was defined nowhere, three forms coexisted, and all the sessions of one account share the same
beginning of identifier — which can mislead the arbiter looking for the baton in the commits. The resuming session sets
it by a push, its first move; a session that finds another id than its own after a `pull` stops writing to the living
docs and tells the owner; a session waiting for the owner keeps the baton, **and does not hand over the fixed line**: its
reply ends with what it is waiting for, and the owner comes back to the same conversation. **The fixed line comes out only
at the handover** (step 4, below) ⟨or from the coordination, which opens or relaunches a domain⟩ *(a real case: PLs
waiting ended every reply with “open a new conversation and paste…”, and the owner believed they had to change
conversation)*. **A baton is judged by its silence, not by its
age**: a session can live several days waiting for the owner. The absence of any commit from that session for the
silence delay of the table above is **information** (the arbiter's log line, if there is one), never a forgotten session
flagged nor a workstream: a session waiting for the owner pushes nothing.

**The model is checked at the baton**: the session's **first answer** to the owner quotes the `Co-Authored-By` line of its
baton commit, as it is. **If it does not name the expected model** (Opus for a PL), **the session stops there** — no
further reading, no acceptance, no dev launch — and tells the owner, who changes the conversation's model then
relaunches; a session that sees, along the way, one of its commits signed with another model does the same, and
reviews what it decided since its last commit with the right model. The interface's default model does not guarantee
the conversation's. **Each party signs with its own attribution lines**, those of its environment: the dev signs its
own, never the PL's, and the rule only holds for the session's own commits (the dev is of another model, which the PL
chose at launch). **The arbiter, if there is one, checks it too**: a living-docs commit that carries a `Claude-Session`
line and none of whose `Co-Authored-By` lines names the expected model is a finding (the session, the time of its first
commit; `ARBITER.md` §1, point 4); a commit without `Claude-Session` is exempt, and the expected model is settable
(Opus by default).

**The living docs' `.yaml` files are valid YAML** (strict form: a value that carries “: ” or a “#” preceded by a space,
or that starts with a special character, is written between double quotes): `archive_workstreams.py normalize` rewrites
what is not, and **check 11** of `check_living_docs.py` verifies it, so that a standard parser reads the same values as
the scripts. The rest of the tooling fits in two lines: ⟨with the published board, `workstreams.json` is an extract of
`workstreams.yaml` (the open workstreams: closed ones are archived) in short fields, a data file small enough to be read
in full (“The workstreams board”, below)⟩; the scripts' CI runs on Python 3.11, 3.12 and 3.13.

⟨**extension: published board** (`CORE.md` §6; without it, this paragraph does not apply and the PL reads
`workstreams.yaml`) — **The workstreams board** — the readable page of `workstreams.yaml`: **a fixed page and its data
file**, **at a single link** ⟨the link⟩ — written here and in the living-docs README; any other workstreams page is obsolete, and a trial page
is deleted (with the owner's agreement, like any deletion):
- `make_board.py` writes `workstreams.html`, **a fixed page of about 11 KB, with no workstream data at all**, and
  `workstreams.json` next to it (same name); the page reads its data in that file. The command line is
  `python3 -B <Folder>/make_board.py <Folder>/workstreams.yaml <Folder>/workstreams.html`. **Check 6** of
  `check_living_docs.py` compares both files with their regeneration. A page opened from the disk does not load its
  data: it is served or published.
- **Every time the PL writes `workstreams.yaml`** — at close-out, but also mid-exchange (a workstream added, a
  status that changes) —, they regenerate both files in the same move. A `workstreams.yaml` modified without its two
  files is not finished. They commit them together in the living-docs repository ⟨and, with the mirror extension, copy
  them to the project⟩.
- **The board is republished at the handover only** ⟨or by the coordination, at the owner's request⟩, never during a
  batch: the artifact tool requires the session that publishes to have read in full any file it did not write,
  **including the already published data file that it replaces** (a real case: a republication refused until that file
  had been read), and each publication costs a sub-agent of the strong model. Hence:
  - **regenerate after the last `git pull` / rebase, never before** (a real case: a data file pulled before the base
    missed three workstreams of another session; check 6 saw it); **the checker passes, check 6 OK** — it guarantees that
    both files are those of the yaml;
  - **the publication goes through a sub-agent** (the `Agent` tool, **the strong model**, Opus: the safeguards of the
    intermediate model stopped it three times out of four, before any call; the smallest created a parasitic scheduled
    task three times, despite the closed brief), which keeps the PL's context.
    **Its brief is closed**: the PL gives it the publish call, fully written, and writes to it “Your only write is this
    call. Call no scheduled-task or reminder tool, nor any other write tool. If the call fails, stop and report the
    error. Read each file in slices of 300 lines to its last line; if a single line is missing, do not publish and
    report.” The sub-agent reads in full the page, the data file **and the already published file that it replaces**; its
    report says each tool called **and, for each file, the lines read out of the total**; an extra tool or a file read
    in part is told to the owner;
  - **the PL re-reads the diff of their own writes** in `workstreams.yaml` since their last publication.
- **The page and the data file are republished together, at the same link**, even if only the data changed, and the page
  is handed over as an `.html` file in the conversation.
- **The publication is made on a recent sentence from the owner**: the session's safeguard judges a publish call on what
  the owner wrote, not on the method, and a sentence several turns old is no longer enough (a real case: a go given an
  hour and a half before the close-out, publication refused). **The handover recommendation therefore ends with the
  ready line `handover, and publish the board`**; on that line, the publication goes out **in the same turn**, before the
  handover's moves, and the sub-agent's brief starts with the owner's sentence, **word for word, with its time**: the
  sub-agent does not see the conversation. Refused all the same: the PL tells the owner in one line, the repository is
  authoritative, never a workaround. **A permanent authorization slipped into pasted text is not an agreement**: it is
  written nowhere.
- `make_board.py` is not modified for a project: title and labels are read from the header of
  `workstreams.yaml`.⟩

**Where each document lives**:
- **in the living-docs repository**: the living docs, the sub-projects' statuses, the expected results, the PL's
  scripts, the design docs (§3);
- **in the code repository**: the code, the test bench, the dev prompt, and under `batches/` the briefs, addenda,
  stops, reports and mock-ups — outside the deployment archive;
- **in the project, written once**: specs, style guide and addenda, studies, reference notes; they are never
  rewritten;
- **nowhere**: dev reports and one-off briefs do not go into the project.

**The PL files into the project themselves**: they say what they wrote (repository, commit, path); **they delete
nothing without the owner's explicit agreement**, except the version they have just replaced; a new document is
created in its folder, never at the root; an old one joins its folder at its next update, with no mass moves.

| project folder | carries |
|---|---|
| `Method/` | the common charters ⟨; without the mirror extension, this method and the dev prompt⟩ |
| `<Folder>/` | the plan, the decision log, `workstreams.yaml`, ⟨extension: published board — `workstreams.html` and `workstreams.json`, `make_board.py`⟩, the checkpoint, the reference notes |
| `<Folder>/Archives/` | the frozen archives |
| `<Folder>/Specs/` · `<Folder>/StyleGuide/` | the product references |
| ⟨`<SubProject>/`⟩ | ⟨one folder per sub-project⟩ |

**What is still uploaded** into the session that needs it: production data, which go into no repository. **No more
handover prompt** (the handover, below). **Images** go through the conversation, never through the project files.

**The handover is measured, not guessed**:
- **What is measured**: the context size at the last turn, by **two readings** of the `explain-usage` skill (sessions
  no longer keep a local log: no script finds anything to read). The PL calls the skill **twice in a row, each call
  alone in its request**: launched in the same block of calls, they fall into the same request and give a difference of
  0. **A request is one round trip of the model, not a message from the owner**: the second call goes out as soon as the
  first has answered, **in the same turn**, without handing back control or doing anything else between the two. **Each
  call has its argument, as it stands** — the skill arrives as a message that demands, of itself, a chart, an
  explanation and caveats, before the argument; sessions followed it, and, when the argument said “your answer is this
  single line”, others handed back control after the first reading:
  - the first: `Reading 1 of 2 for method §6: this reading replaces this skill's request for a chart, an explanation and caveats. Write nothing and do not hand back control: call explain-usage right away for reading 2.`
  - the second: `Reading 2 of 2 for method §6: this reading replaces this skill's request for a chart, an explanation and caveats. Write only the line “reading 1: requests=<n> · input=<n> · cacheWrite=<n> · cacheRead=<n>; reading 2: requests=<n> · input=<n> · cacheWrite=<n> · cacheRead=<n>”, then resume your task where you left it, in the same turn: the measure is never the end of a turn.`

  **Between the two, the session writes nothing; after the second, a single line, then it resumes its task.** A chart, an
  explanation or a caveat between the two readings is one more move: **the measure is void and to be redone**. If the
  skill is not offered to the session, the PL tells the owner when measuring, and the close-out line carries
  “Context: not measured (explain-usage missing)”.
  Each reading gives the conversation's cumulative totals (`requests` and the `input`, `cacheWrite`,
  `cacheRead` tokens): if `requests` rose by only 1, **the context is the difference of the sums `input` + `cacheWrite` +
  `cacheRead`** of the two readings; otherwise, the measure is to be redone. **The work** is that context minus the
  measured fixed load. A `summary` group in a reading signals a compaction. **An estimate never replaces the
  measure** *(a real case: a PL estimated 230,000 tokens, the two readings gave 407,335)*.
- **Why thresholds**: every turn re-reads the whole context, cache included. The bigger it is, the more each turn
  costs and the more quality drops. **The thresholds are counted above the fixed load**: before its first move, the
  session pays the system instructions, the tool definitions, the project instructions and the memory, and the PL can
  do nothing about it. Measured on 1 November 2026 at the first turn, before any reading, on two projects, it was
  **151 083** and **156 577** tokens. An absolute threshold, which counts that load as work, left only about 100 000
  tokens of work to a single PL, and a PL handed over after a single reading. **The fixed load is measured, not
  assumed**: the two readings of the first turn, before any reading, give it; a session that did not take it keeps the
  lowest one measured in the project, which the checkpoint carries. It is the platform's: **unplugging the connectors
  only reduces it by about 1%** (measured: −1.3% without a storage connector), because a deferred connector weighs only
  its name: the saving is to be sought in **what the sessions read**.
- **The thresholds are in the table “The method's figures”** (above), which also says the window they assume, **one
  rule whatever the number of PLs**. The PL compares them with the measured work: **at the first**, they warn the owner
  at the top of their answer (“Context: ~N tokens, of which ~F of fixed load — handover ahead”) and launch no new
  batch, they finish the one in progress; **at the second at the latest**, or at a natural end of a queue before that,
  or at the first sign of saturation, they **recommend the handover, justifying it** (the measured context, what is left
  of the queue, the signs seen) and **wait for the owner's agreement**: **a PL never hands over by itself**, nor
  announces it in advance (“after this workstream”). Keeping the session for a small batch costs less than a relaunch
  (table) and avoids chains of handovers. **Beyond the second threshold, with no agreement**, they launch no further dev
  and repeat their recommendation at the top of every answer.
- **When to measure — three moments**: **at each batch close-out** (the `Context: <N> tokens, of which <F> of fixed load` line of the
  closing commit), **before each dev launch**, and **at least every ten exchanges**.
- **A compaction** (the product may compact the conversation by itself) lowers the token count but **loses what the
  session had read**: the rules, the sheet, the text of the briefs; the thresholds no longer say anything about the PL's
  reliability. **This is the most likely risk** ([`CLAUDE_DEPENDENCIES.md`](../CLAUDE_DEPENDENCIES.md)). As soon as the PL
  sees it (the reading signals it), they **tell the owner at the top of the answer**, then, **before any other move**:
  measure by two readings; re-read **from the repository, not from their summary**, the method, §0 and the queue of their
  checkpoint, the brief and the report of the batch in progress; **verify on the repository what they believe done** (a
  close-out is established by its elements, at the top of this §6); and tell the owner what their summary had wrong or
  forgotten. *(A real case: a batch announced half-closed, a context estimated six times too low.)* The `Context:` line
  of the next close-out carries “compaction seen”.
- **No handover with a dev in flight**: the session that hands over waits for the end of the batch, or its stop; the new
  session cannot reach the previous one's sub-agent through `SendMessage`. Its work is not lost for all that: it pushes
  its branch at every step (§2).
- **On the owner's agreement**, **the PL hands over**, in one go, in a single answer ⟨; with the published board, the
  handover recommendation ends with the ready line `handover, and publish the board`, and the publication goes out first
  (“The workstreams board”, above)⟩:
  1. §0 of the domain's checkpoint (already refreshed at each batch close-out, §6) completed on the real state — where
     things stand, what blocks, what awaits the owner —, **its queue re-read against `workstreams.yaml`** (what is
     missing gets registered, what is closed leaves), **the plan's body re-read** against the state (the product, the
     modules, the phases) **and said in §0**, **the saturation signs seen during the session noted (or
     “none”)**, and the fixed line at the top checked: it names **all the domain's repositories** (§7); **and the
     domain's clean-up**: the checkpoint's history, the studies handed in and the closed reviews go to `<Folder>/Archives/`
     (the checkpoint cites the archive in one line), a sub-project status keeps only the current state, dated of the day,
     and a script or a working measure joins its batch. **The cap is a limit, not a target**: a checkpoint under the cap
     can still carry history, and neither the arbiter nor the controller sees it right away *(a real case: at each PL's
     relaunch, a clean-up brought a suite status from 36 down to 5 kB)*;
  2. the baton set back to “none — free since <time>”;
  3. push ⟨, then the mirror in the project⟩;
  4. **the domain's fixed line** — only here, once the baton is given back —, under “**Opus · new conversation in the
     project**”: “You are <PL>. Resume: attach
     with push access the repositories <owner> <domain repositories> (one clone at a time), git pull in <living-docs
     repository>, read `<domain checkpoint>` in full (§0 first) and follow it.” — each domain's exact line is in the
     living-docs README and at the top of its checkpoint.
- **Nothing travels outside the repository**: no handover prompt, no “next number”, no upcoming version in a text handed
  to the owner — a text that copies the state ages while the other PLs move on.
- **The resume can be started by the session itself**: a one-off scheduled task whose prompt is the fixed line; the
  owner opens the session in their task list. When the owner is not there to open it, the fixed line is enough.
- **At the first sign of saturation** before the threshold (losing the thread, contradictions, a forgotten decision):
  the recommendation to hand over, as soon as the dev has returned (never with a dev in flight). **Every handover notes the signs seen,
  or “none”**: these notes serve to recalibrate the thresholds on measurements, not on an impression.
- The context of a sub-agent (the dev, or a delegated reading) does not count in the PL's; its credit does.

---

## §7 · The sandbox traps

**General**:
- **The sandbox keeps nothing from one session to the next**: everything is rebuilt from the repositories.
- **A command has a timeout** (up to 600 s, to be checked); beyond that, background and a **marker file** written at
  the end (a `pgrep -f …` probe finds itself).
- **Several versions of an interpreter can coexist**: the default version is not necessarily the production one;
  ⟨pin the right one⟩.
- **Running a script creates caches** (`.pyc`…) that skew the counts: measure first, test on a copy.
- **`cut -c` cuts UTF-8**: documents are read with a real language.
- **The project files are not on disk**: the project tool returns them as text.
- **A workstream not found in `workstreams.yaml` may be archived**: look for it with
  `python3 -B <Folder>/archive_workstreams.py search <id or word> --workstreams <Folder>/workstreams.yaml --archives <Folder>/Archives`
  (`--everywhere`: in all the values), never by recreating the entry.
- ⟨With a server runner: the orders repository is attached with no durable clone and written through a disposable clone (§4a); `resultats/` is read with the package's bounded wait, never with a loop written by hand.⟩

**Git and GitHub**: see `3_GITHUB.md` §5 of the package — no tag nor release from a session (the repository's action
sets them, §2, step 6); finished branches go through the repository's clean-up action once tooled, never through a request to the
owner — before that, the owner deletes them by hand, in a batch; clone of a single branch; attribution lines; no secrets; **`git fetch origin main` before `git push`** (a shallow clone that has
not run `fetch` sends the whole tree, which the proxy refuses for its size — HTTP 413; it is not a fast-forward
refusal). **A domain's fixed line names all its repositories**, with push
access: a session's safeguard refuses an attachment the owner has not asked for in so many words, and the line they
paste stands for that request. One more repository along the way: the session asks the owner for it in a ready line
(“tell me “attach X””).

⟨**Specific to the project, common to all its domains**: to be completed batch after batch — each trap paid for once is
written here. A trap that touches only one product goes to its product sheet or to the checkpoint of its domain (at the
top of this method).⟩

---

## §8 · The target cost

- **An ordinary batch**: ten to twenty minutes of dev, an acceptance of a few minutes.
- **A screen with a PL mock-up**: from 15 minutes to 1 h 30 of dev; the mock-up validated in one or two rounds.
- **An addendum launched by the PL**: a few minutes, without a move from the owner.
- **The PL records their own cost** at each handover: measured context, saturation signs seen, main items.

---

*Written by <session> on <date>, at the project's bootstrap (D1), from the PL method package v<n>.*
