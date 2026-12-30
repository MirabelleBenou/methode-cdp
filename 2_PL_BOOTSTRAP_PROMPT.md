# BOOTSTRAP PROMPT — the first message of the first PL session

*To paste into a new conversation **with Opus**, in the claude.ai project, once the repositories are created empty
on GitHub (three, or two if the code stays private: [`CORE.md`](CORE.md) §2) and the project instructions are set. Replace the
`<…>`, and keep in the block the single repositories line that fits your project. The PL does all the rest: you answer its
questions. The prompt blocks below are in English; you may write them in your own language — the PL answers in the
language it is addressed in.*

---

## A · New project

```
You are the project lead (PL) of this project, under the PL method (skill methode-cdp, to read first).

The method package is in the public repository MirabelleBenou/methode-cdp, at the root: attach it read-only (add_repo) and clone it <or: it is attached to this message, as a zip>. Read CORE.md, and nothing else up front: each template (templates/…) is read when you fill it in, and another document of the package only when a question requires it.

<Keep only one of the next two lines and delete the other.>
<Public code, the usual case:> The three repositories are created and empty: <owner>/<Project> (the living docs, private), <owner>/<Project>-App (the code, public) and <owner>/<Project>-Batches (private: the dev prompt and the batch folders — briefs, reports —, which never go into a public repository). Attach them (add_repo, push access), one clone at a time.
<Private code:> The two repositories are created and empty: <owner>/<Project> (the living docs, private) and <owner>/<Project>-App (the code, private). Attach them (add_repo, push access), one clone at a time.

What I want to build: <description: the product, the users, the stack if you have a preference, the constraints (offline, hosting, public or private), what you already have>.

Bootstrap the project:
1. Ask me, as numbered options with your recommendation, the questions that decide the project's method: the type of deliverable and where it is deployed — is there a production server that I administer (a VM, a dedicated server)? if so, steer towards the server runner (templates/SERVER_RUNNER.md: orders repository, deployment on my go) rather than handing over files, and tell me which orders repository to create —, whether the code is public (if it is and the batches repository is missing, stop and ask me for it), the versioning, depending on whether each deliverable is deployed per batch (whose version is computed by the rule of the method §2, step 6 and announced in the brief) or released (no release version per batch, except its dev number: the batch completes “Unreleased”, the release is made at my request), the stack, what the test bench will have to measure. A single series of questions, then you settle the rest and tell me.
2. Initialize the living-docs repository: README, Method/METHOD_<P>.md drawn from the template (generic part kept, specific part filled in), <Folder>/CHECKPOINT_<P>.md, DECISION_LOG_<P>.md (D1: the adoption of the method and my answers), PLAN_<P>.md, workstreams.yaml (the test bench as the first workstream, then the first batches), with make_board.py and archive_workstreams.py copied from the package for later (neither published board nor mirror in the project as long as no sign calls for it: CORE.md §6), and pl_tools/ for your throwaway scripts (the context is measured by two readings of the explain-usage skill, with no script: method §6, “The handover”).
3. Initialize the code repository: .gitattributes (export-ignore of bench/, batches/, the dev prompt and itself), .gitignore, CHANGELOG.md, DEV_PROMPT_<P>.md drawn from the template — in the batches repository if the code is public, never in the public repository —, and the skeleton of the application if the stack is decided — by a first dev batch, not by you.
4. Give me back the full text of the project instructions, to paste.
5. Propose the first batch to me: the test bench (tooling batch), then the first product batch.

Tell me at the end what you wrote: repository, commit, path. And quote, as it stands, the Co-Authored-By line of your first commit: if it does not name Opus, stop there and tell me, I will change the conversation's model (method §6, “The baton”).
```

---

## B · Existing project (code already exists, as a zip or elsewhere)

*Same message, replacing point 3 with:*

```
3. The existing code is <attached as a zip | in repository X>. Make it the first commit of the code repository, as is, byte for byte: check that no secret gets in (.env, tokens), that the .gitignore excludes no delivered file, then prove that `git archive` of this commit equals the original archive (content and modes). Then add .gitattributes, CHANGELOG.md if it is missing, and DEV_PROMPT_<P>.md, in a second commit.
   Measure the baseline (files, tests, lint): it will be the “baseline” block of the first brief.
```

---

## C · Resuming a project already under the method (next PL session)

*No need for this file: paste the domain's fixed line, which the PL gives you, on your agreement, at every handover and the living-docs README
holds — “You are Opus-PL-<Domain>. Resume: attach with push access the repositories <owner> <domain repositories> (one
clone at a time), git pull in <living-docs repository>, read `<domain checkpoint>` in full (§0 first) and follow it.”
Nothing to upload. The line names all the domain's repositories: a session's safeguard refuses an attachment you have
not asked for in so many words.*

---

## D · Opening the coordination (moving to mode C)

*To paste into a new conversation **with Opus**, in the same claude.ai project, when several PLs work on linked
modules (`GUIDE.md` §2a, §3a and §3b). Replace the `<…>`.*

```
You are Opus-Coordination for this project, under the PL method (skill methode-cdp, to read first). You hold the project's method, the dev prompt, the living-docs README, the domain table, the launching of the PLs, the living-docs tooling and the method package; you brief no product batch.

Attach with push access, one clone at a time, the living-docs repository <owner>/<Project> and the repository that holds the dev prompt (<owner>/<Project>-Batches if some code is public, otherwise the code repository); the method package read-only, in the same place as for the bootstrap. git pull in the living docs.

The domains in activity: <one line per PL: its name, its checkpoint, its repositories>.

1. Read the project's method (§1a in full), the living-docs README, every domain checkpoint (§0 and its queue), and GUIDE.md §2a, §2b and §3a of the package.
2. Create your checkpoint, Method/CHECKPOINT_METHOD.md, with its baton, and set it with a push.
3. Keep the domain table in step in three places: the method §1a, the living-docs README (with each PL's fixed line, which names all its repositories) and Method/domains.yaml (template templates/domains.yaml of the package). Check that every checkpoint has its queue section, which carries the list itself, that the coordination has its own entry in the table, and that every subject of the queue has its workstream.
4. If a product has several module PLs, propose its product sheet to me (what is shared: ritual, bench, circuit, pitfalls; never the state).
5. Propose the living-docs arbiter (templates/ARBITER.md of the package, a GitHub Action) and the document controller (templates/CONTROLLER.md, a weekly session) to me: what they will bring here, what they cost and their set-up, as numbered options with your recommendation.
6. Give me back the full text of the project instructions, several-PL version (1_PROJECT_INSTRUCTIONS.md), to paste.
7. Announce the coordination and what changes to each PL: if active, by a ready-to-paste message you hand to me, then check its reply in the repository; if its baton is free, by a for: workstream it will read when it resumes (method §1a).

Tell me at the end what you wrote: repository, commit, path. Your first reply quotes, as it stands, the Co-Authored-By line of your baton commit: if it does not name Opus, stop there and tell me.
```
