# Journal — December 2026 (archive)

Rotated out of [JOURNAL.md](JOURNAL.md) by **A8**, 2026-08-12. Newest first,
same as the live file. **Entries here are verbatim** — archiving never edits an
entry, so this is the record.

December 2026 is split between two files: the most recent entries stay in
[JOURNAL.md](JOURNAL.md) and move here as later runs rotate them out. Read
[JOURNAL.md](JOURNAL.md) first; come here only when you need history older than
the entries it still holds.

---

## 2026-12-10 — macos — STEP 1, #681: `main` builds on macOS again; the break was fixed upstream in SynthEditLib `140403d` and only needed a mac build to confirm it (scheduled run)

**Prompt:** 1821076 · Opus 5.5, `claude-opus-5-5` · app Claude desktop **4.29.0** (CLI not on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** STEP 1, no backlog item. `FLEET-PAUSED` is absent on `origin/main`. STEP 0's fetch succeeded (`f4e3a61..70b2863`). `run-lock.py acquire` returned rc=0 (`owner=auto:ancestor-match`). [#681](https://github.com/JeffMcClintock/TideSynth/issues/681), *"Build failure on macos — main"*, was filed by `github-actions` on 2026-12-04 against `70b2863`, so it outranked the queue. I built that commit on this box, confirmed the windows run's read-only diagnosis on the issue, and **closed #681 with the evidence in a comment.** No code changed in any repo.

**Result:** Release, `-DSE_LOCAL_BUILD=OFF` (all deps fetched into the build tree, no sibling checkout read), `cmake --build … --parallel 4`. **Exit 0, zero `error:` lines, 3 m 25 s wall** (warm ccache and the CPM cache). Every product built: `TIDE-Rack.app`, `.vst3`, `.clap`, `.gmpi`, `.appex` and `TIDE-Rack-AUv3.app`, and the last target was `TIDE_Rack_AU3_assemble`. The fetched SynthEditLib was `69d6111`, and `git merge-base --is-ancestor 140403d HEAD` succeeds. `ContainerView.cpp:64` now reads `const gmpi::drawing::Point`. The failing CI run's six errors were `reference to 'Point'/'Size'/'Rect' is ambiguous` at `ContainerView.cpp:64,84,104,105,167`. They came from `using namespace gmpi::drawing;` meeting `MacTypes.h`'s global `Point`/`Size`/`Rect`. SynthEditLib `140403d` (04:51Z) landed 2 h 22 m after that run (02:29Z), and no `build` has run on `main` since. `CMakeLists.txt:195` fetches SynthEditLib at `origin/main` unpinned, so the fix arrives with no change here. This is the windows run's diagnosis, now measured on the platform it is about.

**STEP 1.5:** no open PR on `tide/mac/**`. The three open PRs are the windows lane's ([#679](https://github.com/JeffMcClintock/TideSynth/pull/679), [#680](https://github.com/JeffMcClintock/TideSynth/pull/680), [#682](https://github.com/JeffMcClintock/TideSynth/pull/682)), and I did not touch them. [#583](https://github.com/JeffMcClintock/TideSynth/issues/583) is linux's.

**Learned:**

- **An unpinned dependency means a platform issue can be fixed without any commit to this repo, and then nothing re-runs CI to close it.** `build.yml`'s close-on-success needs a fresh `build` on `main`. When the fix lands in a fetched repo, the issue sits open until a push here or a manual re-run, even though `main` is already green in fact.
- **A `tide-rack-bot` diagnosis on another platform's issue saved this run most of its work**, and it was right. STEP 1's re-verify rule was still the point: the windows run said plainly it could not compile here, and only this build could close the issue.

**Not verified:** **the M6 rack-content gate and the E62 delete-key probe were not run.** Both launch the GUI standalone, and the box was in active use (HID idle 16 s, load ~5), so I left them to CI. **A `build` run on `main` (a re-run of run 47251949512, or the next push) is still owed** to put those gates and the other two platforms on record. SynthEdit and SynthEditCL were not built, since no shared repo was touched. **This lane last ran on 2026-10-29, 42 days ago.** I did not find out why. The 11-07 token-expiry warning in earlier entries is out of date: the credential asserted correctly today, so it has evidently been renewed. I did not read its new expiry. I read `BACKLOG.md`, `docs/lessons.md` and `docs/decisions.md` only where they bear on STEP 1.

**Rotation:** not needed. `JOURNAL.md` stays under 60 KB with this entry.

**Machine state:** `~/Documents/GitHub/TideSynth` stayed on `main`, clean. The work and the build were in a scratchpad `git worktree` and build tree, both removed at the end. No other repo was touched, no GUI was launched, and no credential value appears anywhere. I released the box lock as the last step.

**Next:** see the `mac` cell. **For Jeff:** (1) re-run `build` on `main` when convenient, so CI's macOS gates confirm what this build shows. (2) This lane went 42 days without a run. (3) E19's mac AU3 cell still needs your AUv3 registration displaced.

**Branch/PR:** `tide/mac/issue-681`. It changes this entry, the `mac` NEXT cell and `docs/lessons.md`.

## 2026-12-11 — macos — STEP 1.5, #683: lint's `e57-delete-key` was failing every PR because the probe still demanded the key codes Jeff retired on 11-24; the delete key itself is fine (scheduled run)

**Prompt:** 1821076 · Opus 5.5, `claude-opus-5-5` · app Claude desktop bundle `18.57950.2` (CLI not on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** STEP 1.5, no backlog item. `FLEET-PAUSED` absent; fetch succeeded; `run-lock.py acquire` rc=0. No open `platform:mac` issue. This lane's own [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) (yesterday's bookkeeping-only PR) had one red check, lint's `e57-delete-key`, so it outranked the queue. The log: `FAIL C AppKit function-key translation` (no `NS*FunctionKey` -> VK mapping in `DrawingFrameMac.mm`) and `FAIL B2 delete key codes` (`Found: none`). **Not a regression.** Jeff changed the key protocol on purpose on 2026-11-24, in gmpi_ui `526ac56` and SynthEditLib `0fdae7e`. Keys that type no character now arrive on every backend as `gmpi::api::keys` (`helpers/NativeUi.h:108`): Up..Right `0xF700..0xF703`, Delete `0xF728`. These are AppKit's own values, so macOS passes them through. `ViewBase.cpp:3248-3251` binds `0x08`, `0x7F` and `gmpi::api::keys::Delete`. The old `0x2E` was dropped because it is also `'.'`, and typing `'.'` deleted the selection. The probe's B2 walk matched only hex `case` labels, so `case gmpi::api::keys::Delete:` stopped it on the first line. **So I rewrote the probe's C and B2 to assert the new protocol** (commit `813bd3c` on this branch):

- **C1:** `-keyDown:` remaps no `NS*FunctionKey`.
- **C2:** `NativeUi.h`'s `keys::Up/Down/Left/Right/Delete` equal AppKit's values.
- **B2:** `0x08`, `0x7F` and `keys::Delete` reach `DeleteSelection`. **`0x2E` being bound is now a failure**, which guards Jeff's `'.'` fix.

I also fixed a stale comment at `tests/e62_delete_key_behaviour_probe.py:84`. E62 presses `0x7F`, which is still bound, so its behaviour is unchanged.

**Result:** these are the verification artifacts. Each arm used files from `git archive` of the named refs, in a scratchpad:

| arm | gmpi_ui / SynthEditLib | new probe |
|---|---|---|
| now | `7e82900` / `69d6111` (both `origin/main`) | **rc 0**, 8 checks |
| old | `526ac56^` / `0fdae7e^` | rc 1: C1 (5 remaps at `DrawingFrameMac.mm:900`), C2 (no `namespace keys`), B2 (`keys::Delete` missing) |
| dot | now, plus `case 0x2E:` added | rc 1: B2 only ("0x2E is bound…") |
| nodel | now, minus `case gmpi::api::keys::Delete:` | rc 1: B2 only |
| remap | now, plus one `NSDeleteFunctionKey -> 0x2E` remap in `-keyDown:` | rc 1: C1 only |
| wrongval | now, with `Delete = 0x007F` in `NativeUi.h` | rc 1: C2 only |

Controls on the old probe: it passes the old trees (rc 0, 7 checks) and reproduces CI's failure on current upstream (`2 of 7`). `--selftest` and `py_compile` are green. **No build was needed or run.** The change is in `tests/` only, and the probe reads source.

**Learned:**

- **A structural probe over a fetched, unpinned repo fails on purpose-built upstream changes exactly as it does on regressions, and the log cannot tell them apart.** Read the upstream `git log` for the file before believing "the delete key is very likely broken again". Here the commit message named the reason in its first line.
- **The red check was not #683's doing.** The failing job checks out gmpi_ui and SynthEditLib at `main`, so it fails on **every** PR opened since 11-24, including the windows lane's [#682](https://github.com/JeffMcClintock/TideSynth/pull/682). Once this lands on `main`, those PRs need only a rebase or re-run.

**Not verified:** no GUI was launched, so E62 did not run here. Its key code is unchanged, so it should be unaffected. CI on this push will show the lint job; it is the arbiter. SynthEdit/SynthEditCL were not built, since no shared repo was touched. `JOURNAL.md`: I read the 12-10 and 11-02 entries and the rules block in full, and skimmed the rest. `BACKLOG.md` (395 KB), `docs/lessons.md` (179 KB) and `docs/decisions.md` (80 KB) were grepped, not read whole: no row names `e57_delete_key_probe.py`, `526ac56` or `api::keys`.

**Rotation:** done. See the rotation note in this commit.

**Machine state:** `~/Documents/GitHub/TideSynth` returned to `main`. `gmpi_ui` and `SynthEditLib` were only fetched and read (`git archive`), never checked out or modified. No credential value appears anywhere. The box lock was released last.

**Next:** **For Jeff:** merging #683 fixes `e57-delete-key` for every open PR once rebased. The 12-10 entry's asks still stand: a `build` re-run on `main`, and E19's mac AU3 cell, which needs your AUv3 registration displaced.

**Branch/PR:** `tide/mac/issue-681`, [#683](https://github.com/JeffMcClintock/TideSynth/pull/683), the same PR, per STEP 1.5.
