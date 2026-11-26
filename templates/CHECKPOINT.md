# CHECKPOINT — <Project> · <domain> · `v<X.Y>`

**Session active: none — free since <date, time>.** *(or: `<short id>`, since <time> — the last eight characters of the
session's identifier, the one in the session attribution line of its commits)*

> **Resume** — the owner pastes into a new conversation of the project, with Opus: “You are Opus-PL-<Domain>.
> Resume: attach with push access the repositories <owner> <Project>, <Project>-App⟨, <Project>-Batches, the domain's
> other repositories⟩ (one clone at a time), git pull in <Project>, read `<Folder>/CHECKPOINT_<DOMAIN>.md` in full
> (§0 first) and follow it.” First move: set the baton above by a push; **the first answer to the owner quotes the
> `Co-Authored-By` line of that commit** (method §6, “The baton”).
> *The line names **all the domain's repositories**: a session's safeguard refuses an attachment the owner has not
> asked for in so many words, and the pasted line stands for that request.*
### <date, time> · <PL session> · entry point of the next session · replaces the checkpoint of <date>

> *Source: private repository `<owner>/<Project>`, `<Folder>/CHECKPOINT_<P>.md`. ⟨With the mirror extension: the
> claude.ai project holds a mirror of it under the same name, copied over by the PL.⟩*
>
> *The checkpoint states the **real** state, measured — not the hoped-for state. **Its §0 is refreshed at each closed batch**; the handover only rewrites a state that is already up to date.
> **It fits under the cap of the method §6**: the fixed line, the baton, the state, the queue, what is needed to resume; the
> history goes to a domain archive (`<Folder>/Archives/CHECKPOINT_<DOMAIN>_ARCHIVE_<date>.md`). Check 10 of the checker
> flags it. **The handover does the clean-up** (method §6): history, studies handed in and closed reviews go to an
> archive; the cap is a limit, not a target.*

---

## §0 · Where we are

- **<Project> is at `v<X.Y>`.** Code fingerprint `<…>`; ritual replayed on <date>: compliant, `<n> passed`.
- **The code repository**: `main` at `<sha>`; the deployment archive is `git archive` of `main`.
- **Since the previous checkpoint**: <the closed batches, cited by their version (or their name) and their D; their
  detail is in the plan's version log, not here>.
- **The method** is at v<n> (<what changed>).
- **The plan re-read**: on <date>, the plan's body (the product, the modules, the phases) against the real state — at
  the handover or at the close-out of a batch that changes the product: <compliant, or what was corrected> (method §6).
- **The decision log**: the next number is read in the log, never from this file ⟨; several PLs: it is reserved by a push at the moment of writing (method §1a)⟩.
- **Open debts**: `<id>` — half a line each (every debt has its workstream, cited by its id).
- **To do by the owner**:
  - <the go line of a release to give, `go release <TAG> <short commit>`>;
  - <deliverable to upload, exact name and sha256>.
  *(Never a branch to delete once the repository's clean-up action is tooled: it takes them away; before that, one line
  “finished branches to delete, in a batch”.)*
- **In flight**: `<id>` — <what is waiting for a test or an outside answer>.

---

## §1 · The first move — clone, ritual

**1. The repositories** (one `add_repo` each, owner `<owner>`, `push` access, one clone at a time):
- `<Project>` → `git clone --depth 1 https://github.com/<owner>/<project> /home/claude/<project>`;
- `<Project>-App` → `git clone --depth 1 https://github.com/<owner>/<project>-app /home/claude/<project>-app`.

Read this checkpoint, then `Method/METHOD_<P>.md` (v<n>).

**2. The base ritual**: <the commands, one per line> — expected, line for line:

```
<expected output of the ritual on the base>
```

Any divergence stops there and is told to the owner.

---

## §2 · The circuit of a batch

<The circuit as it plays out in THIS project, in six short steps — refer to the method for the detail. What has
changed since last time in bold.>

---

## §3 · The queue — to decide with the owner

*This section — `## §<n> · The queue`, §3 here — **carries the list itself**, never a pointer (“everything is in §0”).
The queue carries only **registered workstreams** (method §6): each subject is cited by its `workstreams.yaml` id,
between backticks. A subject that has no workstream yet is registered **first** (upcoming, to brief or debt), then
cited; a closed workstream (accepted or archived) leaves the queue. At every resume and every handover, re-read this
queue against `workstreams.yaml`. The start of this title is the one `queue:` carries in the domain table
(`Method/domains.yaml`): if it is renamed, the `queue:` line of its domain changes in the same commit — the only line of
the table a PL touches.*

- **Decided, to brief first** (D<n>): `<id>` — <…>.
- **Next**: `<id>` — <…>.
- **Upcoming**: `<id>` — <…>.

---

## §4 · The traps seen since the last checkpoint

- <trap — countermeasure>.
- The other traps are in §7 of the method and still hold.

---

## §5 · The PL's cost for this session

- **Opened** on <date time>, **closed** on <date time>.
- **Work done**: <…>.
- **Context**: about <n> tokens at the last turn, of which <f> of fixed load (the thresholds are in method §6).
- **Saturation signs seen**: <losing the thread, contradictions, a forgotten decision — or “none”> (they serve to
  recalibrate the threshold on measurements).
- **Main items**: <…>.

---

## §6 · The documents

**In the `<Project>` repository** (source): <list, with their version>, the design docs (`<Folder>/Design/`).
⟨**The workstreams board**, with this extension: `workstreams.html` (the fixed page) and `workstreams.json` (its data),
published together as an artifact — the link, a single one, is in method §6 and in the living-docs README; to republish
at the handover, at the same link, both together.⟩
**In the `<Project>-App` repository**: the code, `bench/` (v<n>), `DEV_PROMPT_<P>.md` (v<n>), `batches/…`.
⟨**In the project, as a reduced mirror**, with this extension: the product sheet and the checkpoints.⟩
**In the project, written once**: <list>.
**Nothing to upload to the next session**: it resumes with the fixed line at the top of this file.
