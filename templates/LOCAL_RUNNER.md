# The local runner — Claude Code on the owner's PC · v3
### 19 December 2026 (v3) · proven on a real project (nights of screenshots of a game installed on the PC, probes, surveys)

> **What changes since v2.** v2 described a fallback, driven by files, for when the Claude app's bridge was not
> offered. On the first project, the work on the PC became long and regular enough (nights of screenshots, probes of an
> installed game) to deserve **a domain of its own**: a Claude Code session on the PC, which executes without deciding,
> with its checkpoint, its queue and its requests. The bridge remains the way for a short move by the PL; the dialogue
> by files of v2 remains the fallback (§6).

*For work that must run **on the owner's PC** (a game, an installed application, the screen, a piece of hardware) and
that the PL, in the cloud, cannot execute. The rest of the method does not change: the PL briefs and accepts, the runner
executes, the owner decides.*

---

## 1. When to use it

- **A short move by the PL on the machine** (read a file, a screenshot, a command): the Claude app's bridge, when the
  machine is linked (method §1). This document is not needed.
- **Long, repeated or overnight work** (hours of screenshots, a survey of a whole game, a series of probes): **the local
  runner**, a domain of its own (§2), a Claude Code session open on the PC.
- **Neither bridge nor Claude Code session**: the dialogue by files of v2 (§6).
- A batch that only touches code in a repository stays with the dev as a sub-agent, in the cloud (method §5).

## 2. The roles

| | does | does not |
|---|---|---|
| **A domain's PL, or the coordination** | writes the request (`REQUEST.md`) in the batches repository; adds it to the runner's queue; reads the result; re-measures cold; decides what comes next | executes nothing on the PC |
| **Runner** (Claude Code on the PC, Opus) | reads the request from the repository, executes it, writes `RESULT.md` and its logs, pushes; makes the on-screen moves itself; keeps its checkpoint and its queue | decides nothing outside the request: an ambiguous point is a logged stop |
| **The owner** | opens the session and pastes the fixed line; copies the settings when they change; makes the moves the runner cannot make (an overlay to close, an authorization) | does not relay messages; runs neither script nor command |

- **The runner's queue** is filled by the PLs and the coordination, each through a workstream `for:` the runner. It is
  ordered **from the shortest to the longest, grouped by set-up** (what needs the same game open, the same map, the same
  setting goes together).
- **A plan of nights** (by the coordination) when the queue exceeds a night: each night fits in a fixed window (for
  example from 9 pm to 10 am), never a “35-hour night”; the longest last.
- **Every reply to the owner in their language.**

## 3. The project space on the PC

**Never in an application's folders** (game, software): everything lives under `<root>\<Project>\`, created by the PL —
`<root>` is a folder of yours, the same for all your projects (for example `D:\Claude_AI`).

```
<root>\<Project>\
  Exec_PC\     the folder where the runner's session opens (.claude\settings.json, the clones)
  <domain>\    a domain's tools and data (scripts, local config.json, outputs)
```

- **Requests and results live in the batches repository** (`batches/pc-<name>/REQUEST.md`, `RESULT.md`, logs), never only
  on the PC: a PL reads them without the bridge.
- **Heavy files** (images, archives) go through the orders repository's exchange bridge (`transfers/<domain>/`), by a
  throwaway clone, never kept for good.
- **Paths specific to the PC** (the application's installation, the screen size) go into a local `config.json`, ignored
  by git, never hard-coded in published code.
- Sole exception to an application's folders: what it requires to be placed at its end (a hook, a configuration line),
  with a backup of the modified file and one added line at most.

## 4. The session and its sittings

- **The launch**: the owner opens a new session in the Code tab of the desktop app, on the runner's folder, **in
  automatic mode** (the mode that asks only for risky actions; never the mode that skips all permissions), and pastes
  the runner's fixed line (`domains.yaml`).
- **The settings** (`.claude\settings.json`) are broad but bounded: the shell allowed; refused, deleting a file,
  forcing a push, setting a tag, rewriting history, restarting the machine (shutting it down may stay allowed, for a
  night that ends on its own). They live in the living-docs repository; **the owner copies them when they change**: a
  session does not write its own settings.
- **The runner deletes nothing**: what must go is moved into a `_to_delete\` folder that the owner empties.
- **One session, several sittings**: a session chains sittings, nights and requests as long as its context allows;
  each sitting has its workstream entry, the baton stays the session's. **No threshold, no context measure**: the
  automatic compaction takes care of it.
- **A compaction**: tell the owner at the top of the reply; re-read **from the repository** the current request, the §0
  and the queue of the checkpoint; check on the PC (files, processes, `git status`) what you believe done; then carry
  on, night included. A running script does not suffer from it.
- **Push before acting**: the result of what came before is pushed before any move of the night; a long script is
  waited for until it ends, without polling its progress in a loop.
- **In automatic mode, an action judged risky is blocked without a question**: at night, that is a stop logged in the
  result; the sitting's plan puts what needs the owner at the hours when they are there.

## 5. The requests and the queue

1. The PL (or the coordination) writes `batches/pc-<name>/REQUEST.md` in the batches repository: the goal, the steps, what
   counts as success, the checks to make before the bulk of the work, what stops, the estimated duration.
2. They open a workstream `for:` the runner and have it added to its queue (§2).
3. The runner, at its sitting: **a check first** (a sample of the result, looked at before the bulk of the work — that
   is where you see a window in front of the game, a wrong scale); then the work; then `RESULT.md` (which starts with
   “What I am not sure of”) and the logs, pushed.
4. **A failure whose cause is fixed is re-run on its own**; a failed step is re-run as it is, not another one.
5. The PL reads the result, **re-measures cold**, and decides what comes next.

## 6. The fallback by files

When neither the bridge nor a Claude Code session is offered to the PL, v2 remains valid: a `sync\` folder where the
runner writes `STATUS.txt` (a timestamped line rewritten at each step) and `QUESTION.txt`, where the PL writes `GO.txt`
and `ANSWER.txt`, polled every 5 s; no question in the runner's chat once the sync has started; the PL looks at the
check before giving the go-ahead; the owner pastes one line per brief or addendum.

## 7. Traps seen

- **A notification during a screenshot spoils it**: an application's banner (“task finished”) lost a whole night pass.
  Before arming a night: notifications off and “Do not disturb” on — otherwise ask the owner and do not arm; do not
  write to the owner during a pass.
- **Overlays** (mouse, lighting, keyboard software) land on the screenshots: closed beforehand; the runner often cannot
  stop them itself, it is a move for the owner, followed by a check screenshot.
- **A screen in standby that drops out** changes the application window's size: a night resets the window itself
  before each pass.
- **A command file left behind** (a “quit” order set for a night) acts on the next session: before launching the
  application, nothing pending in the commands folder.
- **Line endings**: a Windows clone writes `CRLF` by default; the living docs are written in `LF`
  (`core.autocrlf=false` in the runner's clones), checked before each push.
- **An authorization requested at night has nobody to answer it**: what the sitting needs (writing into an
  application's folder, a setting) is asked during the day, or waits for the next sitting.
