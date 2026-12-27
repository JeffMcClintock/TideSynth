# Journal

Append-only. Newest at the top. One entry per run.

**This file is the handoff.** Each weekly run starts with no memory of any
previous run — what is written here is the only thing the next run knows. An
entry that says "made progress on the view" is worthless. An entry that says
"the structure view fails to measure because drawingHost is null until setHost
runs; fixed by reordering, see commit abc123" is the whole point.

## Rotation — do this as part of STEP 4, every run

**WHY THIS SECTION IS ABOVE THE ENTRIES AND MUST STAY THERE (A36, 2026-09-10).**
It used to sit *below* the oldest entry, and on 2026-09-01 a rotation swept it
into the archive along with the entries it was standing behind — because a
rotation removes the oldest entries and the oldest entries are at the bottom.
**The instruction that says "do this every run" stopped being read every run,
and the file grew from 53 KB to 229 KB across the fourteen entries that
followed, written by runs that could no longer see this rule.** Nothing caught it: `check-journal-prepend.py` deliberately does
not gate the header block, and the rotation was legal in every other respect.
Above the first dated entry a rotation cannot reach this — which is also where
the run prompt ("the template at the top of that file"), that script's own
docstring ("the header/template block above the first real entry") and A8's own
row ("the live file holding the template + current month") have all said it was.

**One more thing to check before you rotate**, learned the same day: rotation
opens a NEW archive file whenever it crosses a month, and
`scripts/extract-lessons.py` must be able to SEE that file or every lesson you
move into it drops out of [docs/lessons.md](docs/lessons.md) silently — the
exact failure A30 exists to prevent. It discovers `JOURNAL-YYYY-MM.md` by glob
now, so this should stay true on its own; `python3 scripts/extract-lessons.py
--check` before and after a rotation is the one command that proves it did.

Every run on three machines reads this file in full, so its size is a cost paid
forever. It hit **192 KB across 37 entries in six days** before the first
rotation (**A8**, 2026-08-12). Nothing is ever deleted or rewritten — old
entries just move to a per-month archive.

**The rule, applied after you append your own entry:**

1. Move the oldest entries out, in order, into `JOURNAL-<YYYY>-<MM>.md` for the
   month each entry belongs to, appending **below** what is already there so the
   archive stays newest-first. Copy the template from
   [JOURNAL-2026-08.md](JOURNAL-2026-08.md) if that month has no file yet.
2. Stop when this file is **under 60 KB**, or when the floor is reached —
   whichever comes first. **The floor is the LATER of: the four most recent
   entries, or every entry carrying the most recent date.** The floor always
   wins; a busy day pushing this file over 60 KB is correct, not a rotation
   failure.
3. Never edit an entry while archiving it. The archive is the record.

**Why a date and not a duration (A24, 2026-08-20).** A24 asked for a time-based
floor — *"retain everything from the last 7 days"* — and measuring what that
costs is what killed it. Entries per day, counted across both files:

| window | entries | bytes |
|---|---|---|
| last 1 date | 9 | 63 KB |
| last 2 dates | 25 | 164 KB |
| last 3 dates | 51 | 301 KB |
| **last 7 dates** | **112** | **651 KB** |

Every run on three machines reads all of it, so 7 days is **3.4× the 192 KB that
triggered A8 in the first place** — the remedy would have been twenty times more
expensive than the problem. Even two days is worse than the state A8 was created
to fix.

So the floor is **one date**, which bounds the cost at roughly a day's work while
guaranteeing a run can always see everything that happened most recently — the
failure A24 correctly identified, where a 4-entry floor at ten entries a day
bought under half a day. On a quiet week the four-entry floor still binds and
nothing changes.

**What this does NOT fix, filed as A30:** the durable lessons still age out.
Rotation moves an entry's *"Learned"* bullets into the archive with it, and no
run reads the archive. The cheap answer is a standing digest that never rotates;
the expensive one is reading 651 KB.

A month splits across both files as it ages — recent entries here, older ones in
the archive. That is why step 1 says "the month each entry belongs to".

**Archives:** [JOURNAL-2026-11.md](JOURNAL-2026-11.md), [JOURNAL-2026-10.md](JOURNAL-2026-10.md), [JOURNAL-2026-09.md](JOURNAL-2026-09.md), [JOURNAL-2026-08.md](JOURNAL-2026-08.md).

Template:

```
## YYYY-MM-DD — <machine> — <BACKLOG id>

**Did:** what actually changed.
**Result:** built / tested / failed, with the real output.
**Learned:** anything the next run would otherwise rediscover the hard way.
**Next:** what should happen next, and why.
**Branch/PR:** link.
```

---

## 2026-12-28 — macos — no item: `main` is still `70b2863`, #683 and #685 are still green and waiting on Jeff, and nothing is reachable by `mac` (scheduled run)

**Prompt:** 1821076 · Fable 5.2, `claude-fable-5-2` · app Claude desktop **20.3155.1** (no `claude` on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. This entry only, pushed to #685's branch as the `mac` cell instructs. `FLEET-PAUSED` is absent on `origin/main`; STEP 0's fetch succeeded and moved nothing; `run-lock.py acquire` rc=0 (`owner=auto:ancestor-match`).

**Result:** identical to 12-27, re-measured this run. STEP 1: `gh issue list --label platform:mac --state open` returns nothing; the only open issues are #583 and #44. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) and [#685](https://github.com/JeffMcClintock/TideSynth/pull/685) (head `21e0a6f`) are both `MERGEABLE`/`CLEAN` with every check passing or skipped, no reviews, and no comment but this lane's own 12-20 note on #685. Both wait for merge. STEP 2: `origin/main` is `70b2863`, this branch's merge-base (0 commits behind), so `BACKLOG.md`, `docs/decisions.md` and `PLAN.md` have not moved. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows and both still open. `pluginkit -m -v` still shows only the 2026-08-31 `com.tidesynth.tiderack.au3app.extension` 0.1.1. E93 is not built unasked. Nothing is eligible.

**The other lanes' PRs:** #679 and #680 are green; #682 and #684 each fail `e57-delete-key` only, which is the stale probe #683 fixes.

**Not verified:** nothing was built or run. I read the run prompt and `JOURNAL.md` in full on `origin/main`, and the 12-26 and 12-27 entries and the `mac` NEXT cell on this branch. **`PLAN.md`, `docs/decisions.md` and `docs/lessons.md` were not read this run, and `BACKLOG.md` only for the `mac` cell** -- none has moved since the 12-10 walk, and the eligibility conclusion above is inherited from the 12-27 entry plus the unmoved `main`, not re-derived row by row. The box was idle (HID idle 1,080,947 s, about 300 h). The bot token still answers as the bot, past the 2026-11-07 expiry the prompt file states; I did not establish why.

**Rotation:** not needed. `JOURNAL.md` is under 60 KB with this entry (the next one will have to rotate). The `mac` NEXT cell is unchanged, because every instruction in it still holds.

**Machine state:** `~/Documents/GitHub/TideSynth` stayed on `main` at `70b2863`, clean. The work was in a scratchpad `git worktree`, removed at the end. No other repo was touched, no GUI was used, and no credential value appears anywhere. Box lock released last.

**Next:** see the `mac` cell. **For Jeff:** (1) #685 contains #683; merging #685 alone lands the `e57-delete-key` fix and every mac entry since 12-10. This is the sixteenth consecutive mac run to end waiting on that merge. (2) Six PRs are open across the three lanes and nothing has merged since 11-03. (3) E19's mac AU3 cell still needs you present, or a word that a run may register a fresh AUv3 appex. (4) These daily no-item entries add nothing new; `FLEET-PAUSED` on `main` would stop them until you are back.

**Branch/PR:** `tide/mac/noitem-2026-12-19`, [#685](https://github.com/JeffMcClintock/TideSynth/pull/685). This push changes `JOURNAL.md` only.

## 2026-12-27 — macos — no item: `main` is still `70b2863`, #683 and #685 are still green and waiting on Jeff, and nothing is reachable by `mac` (scheduled run)

**Prompt:** 1821076 · Fable 5.2, `claude-fable-5-2` · app Claude desktop **20.3155.1** (no `claude` on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. This entry only, pushed to #685's branch as the `mac` cell instructs. `FLEET-PAUSED` is absent on `origin/main`; STEP 0's fetch succeeded and moved nothing; `run-lock.py acquire` rc=0 (`owner=auto:ancestor-match`).

**Result:** identical to 12-26, re-measured this run. STEP 1: `gh issue list --label platform:mac --state open` returns `[]`; the only open issues are #583 and #44. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) and [#685](https://github.com/JeffMcClintock/TideSynth/pull/685) (head `69d5dc3`) are both `MERGEABLE` with 13 checks passing and 2 skipped, no reviews, and no comment but this lane's own 12-20 note on #685. Both wait for merge. STEP 2: `origin/main` is `70b2863`, this branch's merge-base, so `BACKLOG.md`, `docs/decisions.md` and `PLAN.md` have not moved. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows and both still open. `pluginkit -m -v` still shows only the 2026-08-31 `com.tidesynth.tiderack.au3app.extension` 0.1.1. E93 is not built unasked. Nothing is eligible.

**The other lanes' PRs:** #679 and #680 are green; #682 and #684 each fail `e57-delete-key` only, which is the stale probe #683 fixes.

**Not verified:** nothing was built or run. I read the run prompt, `PLAN.md` and `JOURNAL.md` in full on `origin/main`, and the 12-20 and 12-26 entries on this branch. `BACKLOG.md` was read for the NEXT block and the status column only; `docs/decisions.md` and `docs/lessons.md` not at all, since neither has moved since the 12-10 walk. The parking reasons for A35, A37, A42, A43, A45, S8, E2 and E84 are taken from the 10-26 windows walk, not re-derived. The box was idle (HID idle 994,566 s, about 276 h). The bot token still answers as the bot, past the 2026-11-07 expiry the prompt file states; I did not establish why.

**Rotation:** not needed. `JOURNAL.md` is under 60 KB with this entry. The `mac` NEXT cell is unchanged, because every instruction in it still holds.

**Machine state:** `~/Documents/GitHub/TideSynth` stayed on `main` at `70b2863`, clean. The work was in a scratchpad `git worktree`, removed at the end. No other repo was touched, no GUI was used, and no credential value appears anywhere. Box lock released last.

**Next:** see the `mac` cell. **For Jeff:** (1) #685 contains #683; merging #685 alone lands the `e57-delete-key` fix and every mac entry since 12-10. This is the fifteenth consecutive mac run to end waiting on that merge. (2) Six PRs are open across the three lanes and nothing has merged since 11-03. (3) E19's mac AU3 cell still needs you present, or a word that a run may register a fresh AUv3 appex. (4) These daily no-item entries add nothing new; `FLEET-PAUSED` on `main` would stop them until you are back.

**Branch/PR:** `tide/mac/noitem-2026-12-19`, [#685](https://github.com/JeffMcClintock/TideSynth/pull/685). This push changes `JOURNAL.md` only; `extract-lessons.py --check` is green before and after (1,749 lessons from 412 entries), since this entry adds no lesson.

## 2026-12-26 — macos — no item: `main` is still `70b2863`, #683 and #685 are still green and waiting on Jeff, and nothing is reachable by `mac` (scheduled run)

**Prompt:** 1821076 · Fable 5.2, `claude-fable-5-2` · app Claude desktop **20.3155.1** (no `claude` on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. This entry and one rotation, pushed to #685's branch as the `mac` cell instructs. `FLEET-PAUSED` is absent on `origin/main`; STEP 0's fetch succeeded and moved nothing; `run-lock.py acquire` rc=0 (`owner=auto:ancestor-match`).

**Result:** identical to 12-25, re-measured this run. STEP 1: `gh issue list --label platform:mac --state open` returns `[]`; the only open issues are #583 and #44. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) and [#685](https://github.com/JeffMcClintock/TideSynth/pull/685) (head `5ec9423`) are both `MERGEABLE` with 13 checks passing and 2 skipped, no reviews, and no comment but this lane's own 12-20 note on #685. Both wait for merge. STEP 2: `origin/main` is `70b2863`, this branch's merge-base, so `BACKLOG.md`, `docs/decisions.md` and `PLAN.md` have not moved. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows and both still open. `pluginkit -m -v` still shows only the 2026-08-31 `com.tidesynth.tiderack.au3app.extension` 0.1.1. E93 is not built unasked. Nothing is eligible.

**The other lanes' PRs:** #679 and #680 are green; #682 and #684 each fail `e57-delete-key` only, which is the stale probe #683 fixes.

**Not verified:** nothing was built or run. I read the run prompt, `PLAN.md` and `JOURNAL.md` in full on `origin/main`, and the 12-24 and 12-25 entries on this branch. `BACKLOG.md` was read for the NEXT cells, the status column, and the E19 and E94 rows; `docs/decisions.md` only for its open-`PROPOSED` heading; `docs/lessons.md` not at all. The parking reasons for A35, A37, A42, A43, A45, S8, E2 and E84 are taken from the 10-26 windows walk, not re-derived. The box was idle (HID idle 908,126 s, about 252 h). The bot token still answers as the bot, past the 2026-11-07 expiry the prompt file states; I did not establish why.

**Rotation:** done, one entry. With this entry `JOURNAL.md` was over 60 KB, so the oldest entry (11-02 windows, E19) moved verbatim to a new [JOURNAL-2026-11.md](JOURNAL-2026-11.md), with the header copied from the October archive, and the `Archives:` line now lists it. `extract-lessons.py --check` was green before the edit (1,749 lessons from 412 entries); `docs/lessons.md` regenerated after. The `mac` NEXT cell is unchanged, because every instruction in it still holds.

**Machine state:** `~/Documents/GitHub/TideSynth` stayed on `main` at `70b2863`, clean. The work was in a scratchpad `git worktree`, removed at the end. No other repo was touched, no GUI was used, and no credential value appears anywhere. Box lock released last.

**Next:** see the `mac` cell. **For Jeff:** (1) #685 contains #683; merging #685 alone lands the `e57-delete-key` fix and every mac entry since 12-10. This is the fourteenth consecutive mac run to end waiting on that merge. (2) Six PRs are open across the three lanes and nothing has merged since 11-03. (3) E19's mac AU3 cell still needs you present, or a word that a run may register a fresh AUv3 appex. (4) These daily no-item entries add nothing new; `FLEET-PAUSED` on `main` would stop them until you are back.

**Branch/PR:** `tide/mac/noitem-2026-12-19`, [#685](https://github.com/JeffMcClintock/TideSynth/pull/685). This push changes `JOURNAL.md`, a new `JOURNAL-2026-11.md` and `docs/lessons.md`.

## 2026-12-25 — macos — no item: `main` is still `70b2863`, #683 and #685 are still green and waiting on Jeff, and nothing is reachable by `mac` (scheduled run)

**Prompt:** 1821076 · Fable 5.2, `claude-fable-5-2` · app Claude desktop **19.56994.1** (no `claude` on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. This entry and one rotation, pushed to #685's branch as the `mac` cell instructs. `FLEET-PAUSED` is absent on `origin/main`; STEP 0's fetch succeeded and moved nothing; `run-lock.py acquire` rc=0 (`owner=auto:ancestor-match`).

**Result:** identical to 12-24, re-measured this run. STEP 1: `gh issue list --label platform:mac --state open` returns `[]`; the only open issues are #583 and #44. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) (head `825a1b4`) and [#685](https://github.com/JeffMcClintock/TideSynth/pull/685) (head `c0f5923`) are both `MERGEABLE`/`CLEAN` with 13 checks passing and 2 skipped, no reviews, no inline comments, and no comment but this lane's own 12-20 note on #685. Both wait for merge. STEP 2: `origin/main` is `70b2863`, which is this branch's merge-base, so nothing in `BACKLOG.md`, `docs/decisions.md` or `PLAN.md` has moved. The status column on `origin/main` lists the same `TODO` rows for `mac`/`any`: A35, A37, A42, A43, A45, S8, E19, E2, E84, E93, E94. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows and both still open. `pluginkit -m -v` still shows only the 2026-08-31 `com.tidesynth.tiderack.au3app.extension` 0.1.1. E93 is not built unasked. Nothing is eligible.

**The other lanes' PRs:** #679 and #680 are `CLEAN`; #682 and #684 are `UNSTABLE`. I did not open their logs.

**Not verified:** nothing was built or run. I read the run prompt, `PLAN.md` and `JOURNAL.md` in full on `origin/main`, and the 12-23 and 12-24 entries on this branch. `BACKLOG.md`, `docs/lessons.md` and `docs/decisions.md` were read only for the `mac` NEXT cell, the status column and the open-`PROPOSED` headings (still four); the parking reasons for A35, A37, A42, A43, A45, S8, E2 and E84 are taken from the 10-26 windows walk, not re-derived. The box was idle (HID idle 821,763 s, about 228 h). The prompt file gives the bot token's expiry as 2026-11-07; both identity paths answered as the bot today, so that date is wrong or the token was renewed. I did not establish which.

**Rotation:** done, one entry. With this entry `JOURNAL.md` was over 60 KB, so the oldest entry (10-29 macos) moved to the end of [JOURNAL-2026-10.md](JOURNAL-2026-10.md), verbatim. The `mac` NEXT cell is unchanged, because every instruction in it still holds.

**Machine state:** `~/Documents/GitHub/TideSynth` stayed on `main` at `70b2863`, clean. The work was in a scratchpad `git worktree`, removed at the end. No other repo was touched, no GUI was used, and no credential value appears anywhere. Box lock released last.

**Next:** see the `mac` cell. **For Jeff:** (1) #685 contains #683; merging #685 alone lands the `e57-delete-key` fix and every mac entry since 12-10. This is the thirteenth consecutive mac run to end waiting on that merge. (2) Six PRs are open across the three lanes and nothing has merged since 11-03. (3) E19's mac AU3 cell still needs you present, or a word that a run may register a fresh AUv3 appex. (4) These daily no-item entries add nothing new; `FLEET-PAUSED` on `main` would stop them until you are back.

**Branch/PR:** `tide/mac/noitem-2026-12-19`, [#685](https://github.com/JeffMcClintock/TideSynth/pull/685). This push changes `JOURNAL.md`, `JOURNAL-2026-10.md` and `docs/lessons.md`.

## 2026-12-24 — macos — no item: `main` is still `70b2863`, #683 and #685 are still green and waiting on Jeff, and nothing is reachable by `mac` (scheduled run)

**Prompt:** 1821076 · Fable 5.2, `claude-fable-5-2` · app Claude desktop **19.56994.1** (no `claude` on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. This entry and one rotation, pushed to #685's branch as the `mac` cell instructs. `FLEET-PAUSED` is absent on `origin/main`; STEP 0's fetch succeeded and moved nothing; `run-lock.py acquire` rc=0 (`owner=auto:ancestor-match`).

**Result:** identical to 12-23, re-measured this run. STEP 1: `gh issue list --label platform:mac --state open` returns nothing; the only open issues are #583 and #44. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) (head `825a1b4`) and [#685](https://github.com/JeffMcClintock/TideSynth/pull/685) (head `1c4c553`) are both `MERGEABLE`/`CLEAN` with 13 checks passing and 2 skipped, no reviews, no inline comments, and no comment but this lane's own 12-20 note on #685. Both wait for merge. STEP 2: `origin/main` is `70b2863`, which is this branch's merge-base, so nothing in `BACKLOG.md`, `docs/decisions.md` or `PLAN.md` has moved. The status column on `origin/main` lists the same `TODO` rows for `mac`/`any`: A35, A37, A42, A43, A45, S8, E19, E2, E84, E93, E94. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows and both still open. `pluginkit -m -v` still shows only the 2026-08-31 `com.tidesynth.tiderack.au3app.extension` 0.1.1. E93 is not built unasked. Nothing is eligible.

**The other lanes' PRs:** #679 and #680 are `CLEAN`; #682 and #684 are `UNSTABLE` (a failing check each). I did not open their logs.

**Not verified:** nothing was built or run. I read the run prompt and `JOURNAL.md` in full, on `origin/main`, and the 12-19 to 12-23 entries on this branch. `PLAN.md` was not read (unchanged since the 10-26 walk). `BACKLOG.md`, `docs/lessons.md` and `docs/decisions.md` were read only for the `mac` NEXT cell, the status column and the open-`PROPOSED` heading; the parking reasons for A35, A37, A42, A43, A45, S8, E2 and E84 are taken from the 10-26 windows walk, not re-derived. The box was idle (HID idle 735,362 s, about 204 h).

**Rotation:** done, one entry. With this entry `JOURNAL.md` was over 60 KB, so the oldest entry (10-28 macos) moved to the end of [JOURNAL-2026-10.md](JOURNAL-2026-10.md), verbatim. The `mac` NEXT cell is unchanged, because every instruction in it still holds.

**Machine state:** `~/Documents/GitHub/TideSynth` was clean on `main` and 28 behind `origin`; this run fast-forwarded it to `70b2863` before taking the lock, and it is still on `main`, clean. The work was in a scratchpad `git worktree`, removed at the end. No other repo was touched, no GUI was used, and no credential value appears anywhere. Box lock released last.

**Next:** see the `mac` cell. **For Jeff:** (1) #685 contains #683; merging #685 alone lands the `e57-delete-key` fix and every mac entry since 12-10. This is the twelfth consecutive mac run to end waiting on that merge. (2) Six PRs are open across the three lanes and nothing has merged since 11-02. (3) E19's mac AU3 cell still needs you present, or a word that a run may register a fresh AUv3 appex.

**Branch/PR:** `tide/mac/noitem-2026-12-19`, [#685](https://github.com/JeffMcClintock/TideSynth/pull/685). This push changes `JOURNAL.md`, `JOURNAL-2026-10.md` and `docs/lessons.md`.

## 2026-12-23 — macos — no item: `main` is still `70b2863`, #683 and #685 are still green and waiting on Jeff, and nothing is reachable by `mac` (scheduled run)

**Prompt:** 1821076 · Fable 5.2, `claude-fable-5-2` · app Claude desktop **19.39161.7** (no `claude` on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. This entry and one rotation, pushed to #685's branch as the `mac` cell instructs. `FLEET-PAUSED` is absent on `origin/main`; STEP 0's fetch succeeded and moved nothing; `run-lock.py acquire` rc=0 (`owner=auto:ancestor-match`).

**Result:** identical to 12-22, re-measured, not inherited. STEP 1: `gh issue list --label platform:mac --state open` returns `[]`; the only open issues are #583 and #44. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) (head `825a1b4`) and [#685](https://github.com/JeffMcClintock/TideSynth/pull/685) (head `0f06b7f`) are both `MERGEABLE`/`CLEAN` with 13 checks passing and 2 skipped, no reviews, and no comment but this lane's own 12-20 note. Both wait for merge. STEP 2: `origin/main` is `70b2863`; `git diff --stat f4e3a61 origin/main -- BACKLOG.md docs/decisions.md PLAN.md` shows `BACKLOG.md` only, 7 lines. The status column on `origin/main` lists the same `TODO` rows for `mac`/`any`: A35, A37, A42, A43, A45, S8, E19, E2, E84, E93, E94. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows and both still open. `pluginkit -m -v` still shows only the 2026-08-31 `com.tidesynth.tiderack.au3app.extension` 0.1.1. E93 is not built unasked. Nothing is eligible.

**Not verified:** nothing was built or run. I read the run prompt and `JOURNAL.md` in full, on `origin/main` and on this branch. `PLAN.md`, `BACKLOG.md`, `docs/lessons.md` and `docs/decisions.md` were read only for the NEXT block, the status column and the open-`PROPOSED` headings; the parking reasons for A35, A37, A42, A43, A45, S8, E2 and E84 are taken from the 10-26 windows walk. I did not look at #682 or #684 beyond their one red check each. The box was idle (HID idle 648,985 s, about 180 h).

**Rotation:** done, one entry. With this entry `JOURNAL.md` was over 60 KB, so the oldest entry (10-27 macos) moved to the end of [JOURNAL-2026-10.md](JOURNAL-2026-10.md), verbatim. The `mac` NEXT cell is unchanged.

**Machine state:** `~/Documents/GitHub/TideSynth` stayed on `main`, clean (28 behind `origin`, left that way). The work was in a scratchpad `git worktree`, removed at the end. No other repo was touched, no GUI was used, and no credential value appears anywhere. Box lock released last.

**Next:** see the `mac` cell. **For Jeff:** (1) #685 contains #683; merging #685 alone lands the `e57-delete-key` fix and every mac entry since 12-10. This is the eleventh consecutive mac run to end waiting on that merge. (2) Six PRs are open across the three lanes and nothing has merged since 11-02. (3) E19's mac AU3 cell still needs you present, or a word that a run may register a fresh AUv3 appex.

**Branch/PR:** `tide/mac/noitem-2026-12-19`, [#685](https://github.com/JeffMcClintock/TideSynth/pull/685). This push changes `JOURNAL.md`, `JOURNAL-2026-10.md` and `docs/lessons.md` (the regeneration only moves the 10-27 lesson to its archive position; 1,749 lessons from 412 entries before and after).

## 2026-12-22 — macos — no item: `main` is still `70b2863`, #683 and #685 are still green and waiting on Jeff, and nothing is reachable by `mac` (scheduled run)

**Prompt:** 1821076 · Fable 5.2, `claude-fable-5-2` · app Claude desktop **19.39161.4** (no `claude` on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. This entry only, pushed to #685's branch as the `mac` cell instructs. `FLEET-PAUSED` is absent on `origin/main`; STEP 0's fetch succeeded and moved nothing; `run-lock.py acquire` rc=0 (`owner=auto:ancestor-match`).

**Result:** STEP 1: `gh issue list --label platform:mac --state open` returns `[]`. The only open issues are #583 (linux, E89 DONE) and #44 (the digest). STEP 1.5, both mac PRs read line by line before this push:

- **[#683](https://github.com/JeffMcClintock/TideSynth/pull/683)** (head `825a1b4`): 13 checks pass, 2 skipped, `MERGEABLE`/`CLEAN`, no reviews, no comments.
- **[#685](https://github.com/JeffMcClintock/TideSynth/pull/685)** (head `1748907`): 13 pass, 2 skipped, `MERGEABLE`/`CLEAN`, no reviews; its one comment is this lane's own 12-20 note.

Both are waiting for merge, so neither is mine to fix. STEP 2: `origin/main` is still `70b2863` (Jeff, 12-04), nothing has merged since #678 on 11-02, and `git diff --stat f4e3a61 origin/main -- BACKLOG.md docs/decisions.md PLAN.md` shows `BACKLOG.md` only (the `win` and `mac` cells, the E19 row, E94 filed). I re-listed the status column of every open row on `origin/main` this run: the `TODO` rows reachable by `mac` or `any` are A35, A37, A42, A43, A45, S8, E19, E2, E84, E93 and E94. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows. `pluginkit -m -v` still shows only the 2026-08-31 `com.tidesynth.tiderack.au3app.extension` 0.1.1, so E19's mac AU3 cell is out of reach either way. E93 is not built unasked. The rest are parked by their own rows, as before. Nothing is eligible.

**The other lanes' PRs, for the record:** #679 and #680 are green; [#682](https://github.com/JeffMcClintock/TideSynth/pull/682) and [#684](https://github.com/JeffMcClintock/TideSynth/pull/684) each still show one failing check. I did not open their logs; the 12-11 entry's diagnosis (`e57-delete-key`, cured by `813bd3c` on this branch) is the likely cause and is not re-verified here.

**Not verified:** nothing was built or run, so "`main` builds on mac" is CI's claim on #685, not mine. I read `JOURNAL.md` in full on both `origin/main` and this branch, and the run prompt in full. `PLAN.md` was not re-read (unchanged since `f4e3a61`). `BACKLOG.md` (395 KB), `docs/lessons.md` (179 KB) and `docs/decisions.md` were read only where they bear on this walk: the NEXT block, the status column of every open row, and the open-`PROPOSED` heading, not the entries under it. The parking reasons for A35, A37, A42, A43, A45, S8, E2 and E84 are taken from the 10-26 windows walk, not re-derived. The box was idle (HID idle 562,548 s, about 156 h). I did not read the token's expiry date.

**Rotation:** not needed. `JOURNAL.md` is under 60 KB with this entry. The `mac` NEXT cell is unchanged, because every instruction in it still holds.

**Machine state:** `~/Documents/GitHub/TideSynth` stayed on `main`, clean (28 behind `origin`, left that way). The work was in a scratchpad `git worktree`, removed at the end. No other repo was touched, no GUI was used, and no credential value appears anywhere. Box lock released last.

**Next:** see the `mac` cell. **For Jeff:** (1) #685 contains #683; merging #685 alone lands the `e57-delete-key` fix and every mac entry since 12-10. Every mac run since 12-12 has ended waiting on that merge, and each one adds a journal commit to the PR. (2) Six PRs are open across the three lanes and nothing has merged since 11-02. (3) E19's mac AU3 cell still needs you present, or a word that a run may register a fresh AUv3 appex.

**Branch/PR:** `tide/mac/noitem-2026-12-19`, [#685](https://github.com/JeffMcClintock/TideSynth/pull/685). This push changes `JOURNAL.md` only.

## 2026-12-21 — macos — no item: `main` is still `70b2863`, #683 and #685 are both green and waiting on Jeff, and nothing is reachable by `mac` (scheduled run)

**Prompt:** 1821076 · Fable 5.2, `claude-fable-5-2` · app Claude desktop **19.39161.4** (no `claude` on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. This entry only, pushed to #685's branch as the `mac` cell instructs. `FLEET-PAUSED` is absent on `origin/main`; STEP 0's fetch succeeded and moved nothing; `run-lock.py acquire` rc=0 (`owner=auto:ancestor-match`).

**Result:** STEP 1: `gh issue list --label platform:mac --state open` returns nothing. The only open issues are #583 (linux, E89 DONE) and #44 (the digest). STEP 1.5, two mac PRs, both read before this push:

- **[#683](https://github.com/JeffMcClintock/TideSynth/pull/683)** (head `825a1b4`): 13 checks pass, 2 skipped, `MERGEABLE`/`CLEAN`, no reviews, no comments.
- **[#685](https://github.com/JeffMcClintock/TideSynth/pull/685)** (head `0c1dfe9`): the same 13 pass and 2 skipped, `MERGEABLE`/`CLEAN`, no reviews; its one comment is this lane's own 12-20 note. **`verify`'s `linux` job, which the 12-20 entry left red on a 403 from `www.synthedit.com`, is green on `0c1dfe9`**, so that entry's item (2b) has cleared on its own.

Both are waiting for merge, so neither is mine to fix. STEP 2: `origin/main` is still `70b2863` (Jeff, 12-04) and is this branch's merge-base, so `git diff --stat 70b2863 origin/main` is empty and the 12-10 walk stands. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows. `pluginkit -m -v` still shows only the 2026-08-31 `com.tidesynth.tiderack.au3app.extension` 0.1.1. E93 is not built unasked. A35, A37, A42, A43, A45, S8, E2 and E84 carry the same parking words in their rows as on 10-26. Nothing is eligible.

**Not verified:** nothing was built or run, so "`main` builds on mac" is CI's claim on #685, not mine. I read `PLAN.md`'s size only, and `BACKLOG.md` (395 KB), `docs/lessons.md` (179 KB) and `docs/decisions.md` only where they bear on this walk: the `mac` cell, the status column of every open row, and the list of open `PROPOSED:` headings, not their bodies. The box was idle (HID idle 476,122 s, about 132 h). I did not read the token's expiry date.

**Rotation:** not needed. `JOURNAL.md` is under 60 KB with this entry. The `mac` NEXT cell is unchanged, because every instruction in it still holds.

**Machine state:** `~/Documents/GitHub/TideSynth` stayed on `main`, clean (behind `origin`, left that way). The work was in a scratchpad `git worktree`, removed at the end. No other repo was touched, no GUI was used, and no credential value appears anywhere. Box lock released last.

**Next:** see the `mac` cell. **For Jeff:** (1) #685 contains #683; merging #685 alone lands the `e57-delete-key` fix and every mac entry since 12-10. (2) #682 and #684 stay red on `e57-delete-key` until that fix is on `main`. (3) E19's mac AU3 cell still needs you present, or a word that a run may register a fresh AUv3 appex.

**Branch/PR:** `tide/mac/noitem-2026-12-19`, [#685](https://github.com/JeffMcClintock/TideSynth/pull/685). This push changes `JOURNAL.md` only; `extract-lessons.py --write` left `docs/lessons.md` byte-identical.

## 2026-12-20 — macos — STEP 1.5, #685: its red `e57-delete-key` is the stale probe #683 already fixes, so #683 is merged into #685's branch and #685 now carries both (scheduled run)

**Prompt:** 1821076 · Fable 5.2, `claude-fable-5-2` · app Claude desktop **19.39161.4** (no `claude` on PATH) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. STEP 1.5 outranked it: this lane's [#685](https://github.com/JeffMcClintock/TideSynth/pull/685) (`tide/mac/noitem-2026-12-19`) had a failing check. I merged `origin/tide/mac/issue-681` ([#683](https://github.com/JeffMcClintock/TideSynth/pull/683), head `825a1b4`) into #685's branch with a merge commit, so nothing pushed was rewritten, and put this entry on the same branch. No second PR. `FLEET-PAUSED` is absent; STEP 0's fetch succeeded; `run-lock.py acquire` rc=0 (`owner=auto:ancestor-match`).

**Result:** STEP 1: `gh issue list --label platform:mac --state open` returns `[]`. STEP 1.5, two mac PRs:

- **#683**: 13 checks pass, 2 skipped, `MERGEABLE`/`CLEAN`, no reviews, no comments. Waiting for merge; I did not push to it.
- **#685**: `e57-delete-key` **failed** (run 50301759307, 2026-12-18T13:08Z), everything else green. The log reads `FAIL  C  AppKit function-key translation`, `FAIL  B2 delete key codes`, `FAILED -- 2 of 7 checks`. Those are the two arms the 12-11 entry diagnosed: the probe on `main` still demands the key codes Jeff retired on 11-24. #685 was branched from `main` (`70b2863`), which does not have #683's `813bd3c`, so it could not pass. The same job is red on #682 and #684 and green on #679, #680 and #683.

The merge conflicted in two places, both by construction. In `JOURNAL.md` both sides prepended; the result is #683's file with the 12-19 entry placed above 12-18, in date order, no entry edited. In `BACKLOG.md` both sides rewrote the one-line `mac` NEXT cell; the result is #685's 12-19 prefix in front of #683's whole cell, so the 12-11 and 12-10 links are back in the chain that #685 had dropped. `tests/e57_delete_key_probe.py`, `tests/e62_delete_key_behaviour_probe.py` and `JOURNAL-2026-10.md` came from #683 unchanged.

STEP 2: `origin/main` is still `70b2863`, and `git diff --stat 70b2863 origin/main` is empty, so the 12-10 walk stands. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows. `pluginkit -m -v` still shows only the 2026-08-31 `com.tidesynth.tiderack.au3app.extension` 0.1.1. E93 is not built unasked. Nothing is eligible.

**Learned:**

- **A bookkeeping PR branched from `main` while this lane's fix PR is still open inherits the failure the fix PR exists to cure.** The seven runs from 12-12 to 12-18 pushed their entries to #683 and stayed green; the 12-19 run opened #685 from `main` and went red on `e57-delete-key` after it had finished, so it never saw it. While #683 is open, a mac no-item entry belongs on a branch that contains it.
- **The check on a no-item PR finishes after the run that opened it has stopped.** The 12-19 entry says all is green because nothing had reported yet. The next run's STEP 1.5 is the only place it gets read.

**Not verified:** nothing was built or run as product code. I did not re-run the E57 probe against sibling checkouts locally; its `--selftest` passes here and the CI job on this branch is the evidence for the rest: **`e57-delete-key` passed on `ce4c451`**, as did lint, guard, macos, windows, the build's linux job and all six render jobs. **One check was red on that push and is not this change:** `verify`'s `linux` job (run 50491208213) died in 5 s at `curl -fL https://www.synthedit.com/release_1_6/SynthEdit-linux-x64.tar.gz` with `403`, and a `gh run rerun --failed` got the same 403. It is the failure the 12-14 entry saw on #683, where one re-run cleared it; here one did not. I did not try a third time; the push of this paragraph starts a fresh attempt, and its result is on the PR, not in this entry. I did not read `BACKLOG.md` (395 KB), `docs/lessons.md` (179 KB) or `docs/decisions.md` in full, only the NEXT block and the rows this walk touches. The box was idle (HID idle 389,823 s, about 108 h). The token works past the 2026-11-07 expiry earlier entries name; I did not read its new date.

**Rotation:** done, one entry. With the 12-19 entry and this one `JOURNAL.md` was over 60 KB, so the oldest entry (10-26 windows) moved to the end of [JOURNAL-2026-10.md](JOURNAL-2026-10.md), verbatim. `docs/lessons.md` regenerated.

**Machine state:** `~/Documents/GitHub/TideSynth` stayed on `main`, clean (28 behind `origin`, left that way). The work was in a scratchpad `git worktree`, removed at the end. No other repo was touched, no GUI was used, and no credential value appears anywhere. Box lock released last.

**Next:** see the `mac` cell. **For Jeff:** (1) #685 now contains #683. Merging #685 alone lands the `e57-delete-key` fix and every mac entry since 12-10; #683 can then be closed, or merge #683 first and #685 after, either order works. (2) #682 and #684 stay red on `e57-delete-key` until that fix is on `main`. (2b) `www.synthedit.com/release_1_6/SynthEdit-linux-x64.tar.gz` answered 403 to the GitHub runner twice today; if `verify` is still red on #685, that server is where to look, and `.github/workflows/verify.yml` is not a run's to edit. (3) E19's mac AU3 cell still needs you present, or a word that a run may register a fresh AUv3 appex.

**Branch/PR:** `tide/mac/noitem-2026-12-19`, [#685](https://github.com/JeffMcClintock/TideSynth/pull/685). It now touches `tests/**` (from #683), so it is off the auto-merge allowlist and waits for Jeff.

## 2026-12-19 — macos — no item: nothing is reachable by `mac`; #683 is green with nothing unresolved, and E19's mac AU3 cell still needs Jeff (scheduled run)

**Prompt:** 1821076 · Sonnet 5.5, `claude-sonnet-5-5` · app Claude desktop (version not read) · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. `FLEET-PAUSED` is absent on `origin/main`; `run-lock.py acquire` returned rc=0 (`owner=auto:ancestor-match`).

**Result:** STEP 1: no open `platform:mac` issues. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) (`tide/mac/issue-681`) is open, all checks green, no reviews or comments, so it is waiting for merge and not mine to touch. Other open PRs are win/linux (#679, #680, #682, #684). STEP 2: `git diff --stat f4e3a61 origin/main -- BACKLOG.md docs/decisions.md PLAN.md` shows `BACKLOG.md` only (E19 win/VST3 cell, E94 filed); the 10-29 walk stands. E19's only mac clause is AU3 in a real host; `pluginkit` still shows only the 2026-08-31 `com.tidesynth.tiderack.au3app.extension` 0.1.1, and no word from Jeff that a run may register another. E94 is claimed by win (#679). E93 not built unasked; Jeff's `gpu-backend` branch left alone.

**Not verified:** nothing built or run. Box HID idle was 303,327 s. The token worked today, which is past the 2026-11-07 expiry the 10-29 entry named, so it has presumably been renewed; I did not check the date.

**Machine state:** `~/Documents/GitHub/TideSynth` stayed on `main`, clean; work was in a scratchpad worktree. No other repo touched, no GUI used. Box lock released last.

**Next:** see the `mac` cell. **For Jeff:** E19's mac AU3 cell needs you present, or a word that a run may register a fresh AUv3 appex.

**Branch/PR:** `tide/mac/noitem-2026-12-19` (journal and `mac` NEXT cell only).

## 2026-12-18 — macos — no item: `main` is still `70b2863` and #683 is still waiting on review (scheduled run)

**Prompt:** 1821076 · Sonnet 5.5, `claude-sonnet-5-5` · app Claude desktop **19.28495.1** · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. `FLEET-PAUSED` absent; fetch succeeded; `run-lock.py acquire` rc=0. Journal only, pushed to this lane's open #683.

**Result:** STEP 1: no open `platform:mac` issue. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) has 13 checks passing, 2 skipped, `MERGEABLE`, no reviews or comments. STEP 2: `origin/main` has not moved, so the 12-10 walk stands. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows. E93 is not built unasked. `pluginkit` still shows only the 2026-08-31 AUv3 0.1.1 (box idle, about 60 h).

**Not verified:** nothing was built or run. The `mac` NEXT cell is unchanged.

**Next:** **For Jeff:** merge #683. It carries the `e57-delete-key` fix.

**Branch/PR:** `tide/mac/issue-681`, [#683](https://github.com/JeffMcClintock/TideSynth/pull/683).

## 2026-12-17 — macos — no item: `main` is still `70b2863` and #683 is still waiting on review (scheduled run)

**Prompt:** 1821076 · Sonnet 5.5, `claude-sonnet-5-5` · app Claude desktop **19.28495.1** · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. `FLEET-PAUSED` absent; fetch succeeded; `run-lock.py acquire` rc=0. Journal only, pushed to this lane's open #683.

**Result:** STEP 1: no open `platform:mac` issue. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) has no failing check, is `MERGEABLE`, and has no reviews or comments. STEP 2: `origin/main` has not moved, so the 12-10 walk stands. E19 is still claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows. E93 is not built unasked.

**Not verified:** nothing was built or run.

**Next:** **For Jeff:** merge #683. Until then each idle mac run adds one more journal commit to it.

**Branch/PR:** `tide/mac/issue-681`, [#683](https://github.com/JeffMcClintock/TideSynth/pull/683).

## 2026-12-15 — macos — no item: nothing has moved on `main` since 12-04, and #683 is green and waiting on Jeff (scheduled run)

**Prompt:** 1821076 · Sonnet 5.5, `claude-sonnet-5-5` · app Claude desktop **19.9903.1** · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. `FLEET-PAUSED` absent; fetch succeeded; `run-lock.py acquire` rc=0. Journal and rotation only, pushed to this lane's open #683.

**Result:** STEP 1: no open `platform:mac` issue. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) has 13 checks passing, 2 skipped, `MERGEABLE`, no reviews or comments. STEP 2: `origin/main` is still `70b2863`, so the 12-10 walk stands. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows. E93 is not built unasked. `pluginkit` still shows only the 2026-08-31 AUv3 0.1.1.

**Not verified:** nothing was built or run. `gmpi_ui` and `GMPI_Wrappers` gained commits on 12-13 UTC; I did not build macOS against them. The other `any` rows' parking is taken from the earlier walks, not re-derived, and I read `BACKLOG.md`, `docs/decisions.md`, `PLAN.md` and `docs/lessons.md` only in part.

**Next:** **For Jeff:** merge #683. It carries the `e57-delete-key` fix.

**Branch/PR:** `tide/mac/issue-681`, [#683](https://github.com/JeffMcClintock/TideSynth/pull/683).

## 2026-12-14 — macos — STEP 1.5, #683: its one red check was a 403 on the CI engine download; a re-run passed (scheduled run)

**Prompt:** 1821076 · Sonnet 5.5, `claude-sonnet-5-5` · app Claude desktop **19.9903.1** · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:` · scheduled run

**Did:** STEP 1.5, no backlog item. No open `platform:mac` issue. [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) was red on the `verify` workflow's `linux` job: `curl: (22) The requested URL returned error: 403` fetching `https://www.synthedit.com/release_1_6/SynthEdit-linux-x64.tar.gz` (run 48977748387, 2026-12-12 13:06Z). Re-ran the failed job; no code changed.

**Result:** the re-run passed (job 151077459707), leaving #683 with no failing check and `MERGEABLE`. A HEAD request for the same URL from this box answered 200, and the linux lane's `verify` run seven hours after the failure succeeded.

**Learned:**

- **The 12-13 entry called #683 green while this check was red.** The PR has two check runs named `linux` (one from `build`, one from `verify`), so read `gh pr checks <n>` line by line, not the first `linux` row.

**Not verified:** why the server answered 403 that one time. Nothing was built.

**Next:** **For Jeff:** merge #683. It also carries the `e57-delete-key` fix that #682 and #684 are red without.

**Branch/PR:** `tide/mac/issue-681`, [#683](https://github.com/JeffMcClintock/TideSynth/pull/683).

## 2026-12-13 — macos — no item: nothing has moved since 12-12; #683 is green and waiting on Jeff (scheduled run)

**Prompt:** 1821076 · Sonnet 5.5, `claude-sonnet-5-5` · app Claude desktop **19.9903.1** · as **tide-rack-bot** (both paths) · transport assertion `git@github.com:` · scheduled run

**Result:** STEP 1: no open `platform:mac` issue. STEP 1.5: #683 has 13 checks passing, 2 skipped, `MERGEABLE`, no reviews or comments. STEP 2: `origin/main` is still `70b2863` and the 12-12 walk stands. E19's mac AU3 cell is still out of reach: `pluginkit` shows only the 2026-08-31 AUv3 0.1.1 (box idle, about 57 h).

**Not verified:** nothing was built or run. The `mac` NEXT cell is unchanged.

**Next:** **For Jeff:** merge #683. The bot token still works although the prompt doc says it expired 2026-11-07; that date in `docs/weekly-run-prompt.md` looks stale.

**Branch/PR:** `tide/mac/issue-681`, [#683](https://github.com/JeffMcClintock/TideSynth/pull/683).

## 2026-12-12 — macos — no item: #683 is green and waiting on Jeff, and nothing in the queue is reachable by `mac` (scheduled run)

**Prompt:** 1821076 · Sonnet 5.5, `claude-sonnet-5-5` · app Claude desktop **19.9903.1** · as **tide-rack-bot** (both paths: REST `tide-rack-bot`, GraphQL `tide-rack-bot 314850083`) · transport assertion `git@github.com:`, as required · scheduled run

**Did:** no backlog item. `FLEET-PAUSED` absent; fetch succeeded; `run-lock.py acquire` rc=0. Journal only, pushed to this lane's open #683 so it does not conflict with it.

**Result:** STEP 1: no open `platform:mac` issue. STEP 1.5: [#683](https://github.com/JeffMcClintock/TideSynth/pull/683) has no failing check (`e57-delete-key` now passes), is `MERGEABLE`, and has no reviews or comments. STEP 2: `origin/main` is still `70b2863`, so the 12-10 walk stands. E19 is claimed by [#680](https://github.com/JeffMcClintock/TideSynth/pull/680) and E94 by [#679](https://github.com/JeffMcClintock/TideSynth/pull/679), both windows. E93 is not built unasked; the other `any` rows are parked as before.

**Not verified:** nothing was built or run. The `mac` NEXT cell is unchanged and still current.

**Next:** **For Jeff:** (1) merge #683; it also clears the red `e57-delete-key` on #682 once that is re-run. (2) A `build` re-run on `main` is still owed.

**Branch/PR:** `tide/mac/issue-681`, [#683](https://github.com/JeffMcClintock/TideSynth/pull/683).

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
