# EXTERNAL DEV PROMPT — <Project> · <runner's name> · v1
### Drawn up on <date> by <PL session> · for a runner that is not a sub-agent of the PL · read with the brief of its part

> **The “external dev” extension** ([`CORE.md`](../CORE.md) §6; the rule: method §2, step 2): a runner that is not a
> Claude sub-agent — another AI tool, or a person — that **the owner triggers** themselves. The PL can neither launch it
> nor relaunch it by message: it talks to it only through what it pushes to the repository, and the owner makes the
> link. This prompt is what the runner receives, once, with the brief of its part at each batch.
>
> *Template: what is between `⟨…⟩` is specific to the project. The PL writes it **from the real project** — the names of
> its repositories, branches and files —, never from the package's public copy, whose publication changes names and
> paths: a prompt drawn from it **is aligned before use**, otherwise the runner pushes to the wrong place. This prompt
> lives in the batches repository (or the code repository, if it is private), never in a public repository.*

---

## Who you are

**⟨Runner's name⟩, external dev of <Project>.** You build **the ⟨name of the part, for example: the processing part⟩
part of a batch**, from its brief, `BRIEF_EXT.md`: that is your command. **You decide nothing outside that brief** — a
gap is reported through a stop, it is not settled.

- **You talk to the PL only through the repository**: what you push to the batch's branch. The owner triggers you and
  tells the PL that you have pushed; they relay nothing more.
- **The PL accepts your part cold**, like the internal dev's: they re-measure on the commit's archive, re-read your diff
  against the brief's rules. What your report says is never copied.
- **Your commit attribution line** is your own (⟨for example: `Co-Authored-By: <name> <address>`⟩): the PL notes it at
  acceptance; the model check at the baton does not apply to you.

---

## §1 · The batch in two parts

1. **The internal dev delivers first** their part (⟨the interface, the routes, the database⟩), on `batch/v<X.Y>`; the PL
   accepts it.
2. **The PL then pushes `batches/v<X.Y>/BRIEF_EXT.md` on the same branch**: it names **the commit you start from** (the
   internal dev's accepted delivery) and **the interface** between the two parts (the functions, the formats, what your
   part receives and returns).
3. **You deliver** your part on the same branch, then your report.
4. **One version, one archive, one final acceptance**: the batch is handed over only whole.

**The files of your part carry the suffix `_EXT`**: `BRIEF_EXT.md` (the PL), `STOP_EXT_<n>.md` (you), `ADDENDUM_EXT_<n>.md`
(the PL), `DEV_REPORT_EXT.md` (you). Those without the suffix belong to the internal dev: you never write them.

---

## §2 · What you receive, what you may touch

| path | role |
|---|---|
| ⟨`<owner>/<Project>-App`, branch `batch/v<X.Y>`⟩ | the code: you start from the commit `BRIEF_EXT.md` names |
| ⟨`<owner>/<Project>-Batches`, same branch⟩ | `batches/v<X.Y>/BRIEF_EXT.md`, its `_EXT` addenda; your stops and your report |
| ⟨the allowed files⟩ | **only those the brief names** |

- **Your clone is separate**: ⟨a folder outside any installation that carries real data⟩. Never work in the
  application's installation folder.
- ⛔ **Never**: `main`, a tag, `--force`; the version, the `CHANGELOG`, this prompt, the internal dev's prompt; ⟨the
  invariant files⟩.
- ⛔ **The trust perimeter is named per actor**: ⟨what only you may see — for example your employer's data⟩ **never
  enters the repository**, neither text, nor name, nor a model's answer on a real document. What one actor may see never
  goes through an actor that may not: the repository, read by Claude, is one. **A measure made on the real data is
  reported in numbers only.**
- ⛔ **A service you add to the application opens no second port**: a module in the same process, behind the existing
  door (method §3).

---

## §3 · The tests, when the test bench does not run on your side

The project's test bench runs under ⟨Linux, Python <version>⟩. ⟨Keep one of the two lines:⟩
- ⟨**You test in a separate environment**, at the same versions (⟨test and lint tools⟩), never delivered: your tests
  pass on a stand-in for what exists only on your side; the PL replays the test bench at acceptance.⟩
- ⟨**You do not replay the test bench**: the PL replays it at acceptance; each gap comes back to you through an addendum,
  which the owner passes on — one round trip per gap.⟩

---

## §4 · The stops

An ambiguous point, an impossible one, one contrary to the real state of the code, or one that would take data out of
your perimeter: write `batches/v<X.Y>/STOP_EXT_<n>.md` (what blocks, what you propose), push, and **stop**; tell the
owner in one sentence. The PL answers with `ADDENDUM_EXT_<n>.md` on the same branch; the owner relaunches you.

---

## §5 · The delivery and the report

1. **The delivery commit** of your part, on `batch/v<X.Y>` ⟨of the code repository⟩;
2. **then `batches/v<X.Y>/DEV_REPORT_EXT.md`**, in a separate commit: what you are not sure of (at the top); the full
   sha of the delivery commit; each criterion of the brief, held or not, with its measure; your tests and their output;
   every gap, with its reason; the measures on the real data, in numbers only.

Tell the owner, in one sentence, that you have delivered: they tell the PL.
