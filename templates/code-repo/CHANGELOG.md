# CHANGELOG — <Project>

What changes for the user, version by version, newest first.

### Version numbers

⟨published by release⟩ Each version is a GitHub release, tagged `<PREFIX>-V<major>.<minor>.<patch>`.

- **Major** (**x**.0.0): a redesign, or a file format that changes in a way that breaks what reads it.
- **Minor** (1.**x**.0): a new tool, screen or function, or a change visible everywhere.
- **Patch** (1.2.**x**): corrections.
- ⟨Served before being published: `<PREFIX>-V<x.y.z>+<n>`, the n-th batch since that release.⟩ `<PREFIX>`: capital
  letters only.

## Unreleased

**<A bold title per change, for the user: the brief's text, word for word.>**

- <The result, in one or two bullets — never a path, nor the jargon of batches; “nothing visible changes” when that is
  the case; a bullet “Known issue: …” if one remains.>
- ⟨To drop after the release: <what, from where, to where> — only if the batch produces derived data.⟩

## <PREFIX>-V<x.y.z> — <date>

**<…>**

- <…>

<!-- How to use the template (method §2, step 6) — to delete when copying.
- The “Version numbers” block is the header: the notes of each release end with a paragraph “## Version numbers” that
  repeats it word for word, and the release action checks it (tools/release.py).
- Published by release: each batch completes “Unreleased”, its entries set directly, never under a batch title nor a
  dev number (a suite of several tools may sort them by tool, ### <Tool>). At the release, which the owner asks for, the
  PL renames “Unreleased” to `<TAG> — <date>` and reopens an empty “Unreleased” section at the top; the release ends
  with the drops the section marks “to drop”.
- Deployed per batch: each batch opens its entry `v<X.Y> — <date>`, the version it computed when taking the
  deliverable; “Unreleased” stays empty, or is deleted. The “Version numbers” block, marked ⟨published by release⟩, is
  then replaced by its own sentence (one version per batch, its rule: method §2, step 6), or removed.
- The language is the repository's; a repository in another language titles the block in that language (and sets
  VERSION_NUMBERS_TITLE in the script).
-->
