# Lessons — the standing digest

**Every run reads this. Rotation cannot age it out — that is the whole point.**

`JOURNAL.md` is rotated to stay under 60 KB (**A8**, floored by **A24**), and no
run reads `JOURNAL-<YYYY>-<MM>.md` — the prompt's reading list names the live
journal only. So until **A30** a lesson was load-bearing for about a day and then
silently stopped being read, while the entry that carried it sat in an archive
nobody opens.

**This file is GENERATED. Do not hand-edit it** — run
`python3 scripts/extract-lessons.py --write`. It is rebuilt from both journal
files, so it cannot drift from them, and adding a lesson means writing a
**Learned** bullet in your entry exactly as you already do.

**One line per bullet: the claim, not its working.** The journal's convention is
that each Learned bullet opens with a bold claim and then argues it; this keeps
the claim and drops the argument. Measured when this file was last written: the
Learned sections are **531 KB** across **411** entries, so copying them
whole into a file every run reads would be worse than the 192 KB that triggered
A8. This is **174 KB / 1761 lessons — 3.1x smaller**, and represents
**every** entry that has a lesson, none dropped.

**To read the working**, find the entry by its date and machine — in
[JOURNAL.md](../JOURNAL.md) if recent, else the archive for its month:
[JOURNAL-2026-10.md](../JOURNAL-2026-10.md), [JOURNAL-2026-09.md](../JOURNAL-2026-09.md), [JOURNAL-2026-08.md](../JOURNAL-2026-08.md).

**This file GROWS, and someone will have to prune it.** ~4 lessons an entry at
~90 bytes is ~360 bytes per entry, and this fleet writes ~10 entries a day —
roughly **3.5 KB a day, ~100 KB a month**. Affordable today at 56 KB; not by
October. Stated here rather than discovered later, because that is exactly how
A8 happened.

**Pruning means fixing the SOURCE, never editing this file or the archive.** It
is regenerated from the journals, so a lesson that no longer holds is corrected
by a newer entry saying so. The lever nobody has pulled yet: drop `SOURCES`'
archive file once its lessons are genuinely spent, which halves this at a
stroke — that is a judgement call and belongs to Jeff, not to a run.

## 2026-11-30

**windows — E19: the win/GMPI venue exists after all (it is SynthEdit), the cell fails in it, and the installed module nearly got the blame (scheduled run)**

- A failing shared guard is a claim about two repos, and one of them may have moved on purpose.
- A case-sensitive grep manufactures regressions.
- Re-point a stale guard, never relax it, and prove the difference with its own must-fail control.
- Prepending to a file whose header contains a TEMPLATE needs an anchor inside your own entry.
- A `.gmpi` measured on this box is Jeff's installed one unless you prove otherwise.
- An id-preserving byte patch is a legitimate way to break a registration tie.
- `-factorysemsfolder` + `-rescan` does not touch the developer's SynthEdit.
- A wrapper is doing more than it looks.
- A diagnostic that reports a failure without naming what it looked at costs a run.

## 2026-11-23

**windows — E95: both halves of it were wrong. The module drag was a missing `PointerFlags::New` in the SHARED command channel, the cable was being made all along and only the probe's readout was wrong, and E19's win/STANDALONE cell now passes all six clauses (scheduled run)**

- `SE_TRACE_INPUT` is the instrument for any "the editor ignored my gesture" question, and it already exists.
- `captureObj=1` does NOT mean what you want it to mean.
- Do not pick a success detector that is one layer above the thing you are testing.
- "Both gestures pass on macOS" was an inference, not a measurement, and it is the sentence that made E95 look like a platform defect.
- A fidelity gap in a test channel reads exactly like a product defect.

## 2026-11-16

**windows — E19: the win/STANDALONE venue is built and the cell fails on a real defect — no standalone probe could connect on this platform at all, and now that one can, rack drags turn out to do nothing (scheduled run)**

- the trap that cost the most, and it is not DPI
- Rack coordinates are not portable between platforms, and DPI is not the reason.
- `Out L` was wrong too, by less
- A Git Bash heredoc eats a backslash.
- The app's stderr through a redirect is block-buffered

## 2026-11-02

**windows — E19: the win/VST3 cell passes pixel diff and int/enum in REAPER, run twice with identical numbers — and a stray click reached the developer's Outlook before the input gate existed (scheduled run)**

- four Windows-only traps, and what makes them expensive is that all four present as the PLUG-IN misbehaving
- `MOUSEEVENTF_ABSOLUTE` without `MOUSEEVENTF_VIRTUALDESK` maps onto the PRIMARY monitor, not the virtual desktop.
- An unconditional `Escape` closes the floating FX window
- `GetAncestor(editor, GA_ROOT)` answers 0 here
- `SetForegroundWindow` is refused to a process that does not own the foreground window.

## 2026-10-01

**macos — STEP 1.5: #585 (A36) re-conflicted in `JOURNAL.md` alone, fifth cell running; `main` green after Jeff's slider switch; STEP 2 walked, nothing eligible (scheduled run)**

- The app version moved from 2.9939.4 to 2.16120.0 between the 09-30 and 10-01 cells
- Nothing new about the livelock.

**windows — STEP 1.5: three content re-syncs never moved #618's merge-base, and a real merge did; the A38 probes' verdict flipped twice on fleet movement alone (scheduled run)**

- A content re-sync is not a merge, and only the merge moves the merge-base.
- "Zero diff in the contended file" is a durable resting state for a long-lived branch; "current copy of the contended file" is not.
- A probe whose fixture is the live fleet has a shelf life, and its pass is not evidence a reader can re-check.
- Run a PR's own verification artifact during STEP 1.5, not just the lints.
- A recorded debt can outlive its stated precondition.

**windows — correction: the lane-sweep probe DID finish, and it plus #627's own merge confirm #618's zero-diff resting state (scheduled run, continuation)**

- Re-read a backgrounded command's output file immediately before you commit the entry that describes it.
- An allowlist-eligible PR merges faster than a run can revise it — about two minutes here.
- The zero-diff resting state is now measured, not just argued.

**windows — the queue reopened: all eleven PRs merged, A41 taken and measured, and the probes' verdict had THREE causes rather than one (scheduled run)**

- An unrecorded input can become unrecoverable, and then the measurement is simply lost.
- A silent skip and a hard failure differ most when the input is partly available.
- Archiving a row has a blast radius in the NEXT block's history, not just its present.
- A `DONE` row and an archived row are not two states but one edit.
- "May proceed meanwhile: EVERYTHING, without exception" is a claim about a question, and a row can still fall inside it.
- Thirteen cells of pure STEP 1.5 ended the moment a human merged

## 2026-10-02

**macos — E85: `clap_plugin_gui.show()`/`.hide()` now report success; A/B 3/3 on macOS, with the probe's editor arm ported to Cocoa (scheduled run)**

- E85 was not Windows-specific, and a mac bare host reproduces it exactly.
- An NSView parent can be made fully headless from C without a `.m` file.
- `FETCHCONTENT_SOURCE_DIR_GMPI_WRAPPERS` is the one-variable A/B for a wrapper change.
- A `.clap` bundle's directory name must match its binary name.

## 2026-10-03

**macos — E87: its Accept is met on `main` -- the second merger renumbered, `Plat` untouched; the general form filed as A42 (scheduled run)**

- E87 resolved itself the way it said it should, through a run doing a re-sync, not through anyone taking E87.
- `check-id-refs.py` passes on a renumbered id, but that does not mean every old mention is right.
- To check an Accept that reads "a lint is rc=0", break it back to the predicted failure first.

## 2026-10-04

**macos — STEP 1.5: #631 (E85) went `DIRTY` in `JOURNAL.md` when #632 landed; re-synced, E87 archived, no backlog item (scheduled run)**

- A branch that stays open across another run's merge must insert its journal entry below the newer one, not on top.
- Taking the other open branch's rotation blob verbatim works.
- Putting a lane's bookkeeping on its own open PR's branch removes the conflict at the source.

## 2026-10-05

**macos — E88, VST3 on macOS: activate-then-state plays silence with or without the run loop; the probe now loads a bundle on macOS; fix not chosen (scheduled run)**

- The macOS run loop rescues CLAP's controller queue, but not VST3's restore.
- `CFRunLoopRunInMode` returns at once on a loop with no sources.
- A host stub has to count `restartComponent`.

**windows — E86: the processor-only VST3 finding reproduces, and its "unknown to fix" is now ONE MEASURED LINE; the fork escalated as a PROPOSED entry (scheduled run)**

- "Unknown to fix" is sometimes one line, and the cheap way to find out is to patch, measure and revert.
- The strongest evidence for a fix being sufficient was a DIFF OF THE STDERR, not a count.
- An idempotence guard is a thread-safety claim in disguise, and adding a caller is what tests it.
- An idempotent function that returns a COUNT lies to its second caller
- `docs/decisions.md` being denied on the auto-merge allowlist makes the split MANDATORY, not stylistic.
- The invisible-HWND arm has a hard boundary, and E19's remaining clause is on the wrong side of it.

## 2026-10-06

**macos — STEP 1.5: #635 re-conflicted BOTH mac PRs (#631, #633); both re-synced, and they now merge cleanly with each other too (scheduled run)**

- One auto-merged bookkeeping PR from another lane re-conflicts every open PR in this lane at once.
- Two branches that each create the month's archive file collide add/add even when they agree on its content.
- Where you insert a journal entry decides which other open PR you collide with.
- Rotation can reintroduce a conflict.

**windows — E76: the Accept's free branch had been takeable for 36 days, and the fix is a guard that tested existence where a zero-length file exists (scheduled run)**

- "Needs a ruling" attaches to an OPTION, not to a row, and a fork can have one branch free.
- An existence check is not a non-emptiness check, and the difference is exactly the case a crashed process produces.
- `wave` raises `EOFError` whose `str()` is empty.
- A vacuity control must be pinned to a commit, or it inverts when the fix lands.
- A docstring can be corrupted into something syntactically valid and semantically wrong, and only the rendered output shows it.
- A cancelled CI job is reported as `fail`, and the difference is one API field.
- The bookkeeping/code PR split forbids markdown links across the seam.

**linux — E88: the VST3 half is FIXED and measured 3/3, and the SDK's own annotation is what settles that the order is legal (scheduled run)**

- When a row calls a fix a three-way choice, read the SDK's own annotation before picking.
- The best statement of this bug was already a comment in the tree.
- An objection of the form "that would put X on the audio thread" needs checking against where X already runs.
- `start_processor` does not restart a processor, it constructs a new one.
- `sendParameterToProcessor`'s Blob arm uses throwing `std::get` where the startup seeding uses `std::get_if`.
- `GMPI_WRAPPER_FOLDER_OVERRIDE` silently deletes SynthEdit's VST3 export template from the build
- `check-id-refs.py` and `check-backlog-diff.py` pull in OPPOSITE directions on a row split, and only one edit satisfies both.
- `nohup cmd &` inside the Bash tool reports the SHELL's exit, not the command's, and the command keeps running.
- `pkill -f '<pattern>'` matched my own shell and killed it with exit 144 — the fifth time this fleet has paid for that
- A command ending in `grep -c` reports the TASK as failed when the count is zero.

**linux — the merge sweep Jeff asked for: all three PRs landed, five rows archived, and CI closed half of E88's own stated gap (interactive, Jeff directing)**

- Merge order decided what got verified, and nobody planned it.
- "Compiled on three platforms" and "verified on three platforms" are different claims
- When two lints disagree, read the source of the one that is still failing.
- A lint reports its first failure, not its last.
- Archiving N rows has a blast radius of N NEXT-cell clauses

## 2026-10-07

**macos — E91: AU3 does not have E88's defect, measured 3/3 in-process with a control that goes silent; AU2's half was dead code and is filed as E93 (scheduled run)**

- Check that a row's cited line is live code before porting a defect's shape to it.
- A "round-trip" readback can be a write.
- A control that will not fail is a finding about the probe, not about the code.
- An appex's own link line, minus `-e _NSExtensionMain`, is an in-process AUv3 host.
- The installed AUv3 on this box is pre-E71
- `timeout` is not on this box

## 2026-10-08

**macos — no item: STEP 1 and 1.5 empty, STEP 2 re-walked and nothing is eligible for `mac`; E92 is Linux-only by its own guard (scheduled run)**

- Check a row's platform guards before you trust its `Plat` cell.
- Neither `claude` nor its CLI version is on this box's `PATH` for a scheduled run.

## 2026-10-09

**macos — no item: STEP 1 and 1.5 empty, and since the 10-08 walk BACKLOG, decisions and PLAN have changed only in the `mac` cell (scheduled run)**

- When nothing in BACKLOG, decisions or PLAN has moved, one `git diff --stat` against the last walked sha settles STEP 2.

## 2026-10-10

**macos — no item: STEP 1 and 1.5 empty, and nothing eligible for `mac`; E81's ruling leaves #643 measuring a route `main` no longer uses (scheduled run)**

- A ruling can make an open PR's evidence stale without touching the PR.
- One red `main` run is not a platform break until you read its log.

## 2026-10-11

**macos — no item: STEP 1 and 1.5 empty, and since `07b0172` only the 10-10 `mac` cell moved, so the walk stands (scheduled run)**

- nothing that an earlier entry does not already say

## 2026-10-13

**linux — E89: a box-scoped run lock, whose first version let #583 straight through at the exact 5.6 s gap (scheduled run)**

- A fix whose own probe is green can still be the defect.
- `ps` cannot identify a scheduled run on this box.
- Ask when a late detector could first have seen anything.
- `O_EXCL` over `flock` when the lock's value must be read by a different process.
- A barrier file is what makes a race harness race.
- Pin the broken configuration as its own arm.
- An escalation can outlive the row that raised it, and no check looks.
- `grep -oE` with a wide fixed-width prefix over `BACKLOG.md` backtracks catastrophically.
- `os.kill(pid, 0)` has no Windows equivalent worth shipping unverified

**windows — the merge sweep Jeff asked for: #643 landed, and #652 did NOT, because measuring its Windows path showed `release` cannot release (interactive, Jeff directing)**

- "Measure before you merge" earned its keep on the first try, and the thing it caught was not the thing the PR flagged.
- A platform fallback can be safe in one verb and broken in the other.
- Nine green arms out of thirteen is not "mostly working" when the four reds are all one direction.
- A conditional instruction is still a condition.
- Merging another lane's PR is cheap; judging its evidence is not, and the mechanical rule covers only the first.

**windows — no item: the queue is empty for `win`, and the run's finding is that this lane was never halted — the box is WEEKLY and the digest assumes daily (scheduled run)**

- A fleet-liveness threshold is only as good as its cadence assumption, and the assumption is in a comment rather than in data.
- A `PROPOSED:` entry's blanket "parks nothing" line can be wrong about exactly one row — the row whose deliverable is the thing being decided.
- A42's branch sweep is not theoretical.
- A STEP 4 debt for work a run has no memory of is discharged by pointing at the PR, not by writing the entry.
- Read a row's platform guards on YOUR platform even when another box already read them on theirs.

## 2026-10-14

**windows — A44 closed WONTFIX on Jeff's question, and the honest answer was that the row overstated itself (interactive, Jeff directing)**

- A run that files a row should be willing to argue against it when asked, and the honest reckoning is usually narrower than the filing.
- Check whether a neighbouring alarm already covers the scenario before arguing a detector matters.
- "No information" is a sharper claim than "false alarm", and it is sometimes the one that closes a row rather than escalating it.
- A note is the right fix when a section is noisy for more than one reason.
- Heredoc backslash mangling bites hardest when patching source that contains `\n` as two characters.

**windows — E89 DONE and the box lock is live; four stale mac issues closed; and the link break that stopped #652 was Jeff's own cross-repo WIP, not this fleet's doing (interactive, Jeff directing)**

- A bookkeeping-only PR going red is a free diagnosis: it says the cause is not in this repo.
- Check before attributing a break to your own merge.
- An auto-filed issue whose branch is deleted is immortal.
- `GIT_TAG origin/main` makes a dependency's WIP your build's WIP.
- A fix that is inert on the platforms you cannot test is worth more than a fix that is merely small.

## 2026-10-16

**linux — E92: its Accept is MET on SE16 `origin/master` — Jeff's own commit answered the ruling the row was parked on, and four configures here measure it (scheduled run)**

- Before filing the `PROPOSED:` entry a NEXT cell asks for, re-read the GATED file at `origin`.
- A ruling can arrive as a commit in the GATED repo rather than as a merged `PROPOSED:` entry, and a run has to look there to see it.
- A configure-time Accept is cheap to measure and worth its control.
- "Linux-only in fact" has a shelf life of one platform-guard edit.
- The box lock's first live acquire resolved the agent process by ancestor walk

## 2026-10-20

**windows — no item: the queue is empty for `win` for the fourth time, and the cause is finally measured — this box almost never runs in its scheduled slot (scheduled run)**

- Check your own start time against the task's `nextRunAt` before saying anything about a lane's health.
- A missed slot caught up at app launch is strictly worse than a skipped run, for any work that needs an idle machine.
- `cronExpression` alone does not tell you when a task runs; `nextRunAt` tells you how it is interpreted.
- Converting a UTC timestamp to a weekday is worth doing with the timezone database rather than by eye.
- A row can answer an old row's explicitly-undiagnosed observation without re-filing it.

## 2026-10-23

**macos — no item: STEP 1 and 1.5 empty, #643 merged, and the new `any` rows A43 and A45 are both parked (scheduled run)**

- A lane's gap in the journal can be missing firings, not runs that wrote nothing.

## 2026-10-25

**macos — E82: the WT LFO's `Wave points` menu is offered and the DSP obeys it — both clauses measured on the standalone with the screen locked, A/B/A/B through the adaptor's own trace (scheduled run)**

- A channel `--drag` from the module browser selects the row and drops nothing; a `--double` click places the module.
- The context menu follows the SELECTION, even over empty canvas.
- When a parameter change leaves no trace, force a rebuild and read the fresh instance.
- `--render-audio` cannot measure a TIDE rack today, and says so in its result.
- "Needs an idle box" is one command away from being a fact rather than a mood.
- A locked screen stopped nothing in this toolchain.

## 2026-10-26

**linux — E19: the linux VST3 cell passes animation, pixel diff and the int/enum menu clause in REAPER (scheduled run)**

- A cold VM can make REAPER run ~44 s behind wall time, and nothing in the plug-in's trace shows it.
- E82's rebuild trick works in a host, and its trace does not need a cable.
- Dragging from a jack that already carries a cable picks that cable up
- Under weston, a GMPI context menu and its submenu are separate override-redirect X windows

**windows — no item: this lane finally got the idle evening box it has been blocked on for five runs, and the queue had nothing left for it — E19 was claimed by the linux lane nine hours earlier. What delivered the idle box was a **13-hour clock error** (scheduled run)**

- A workstation's clock can be hours wrong for most of a day, and then a routine NTP sync becomes a scheduler event.
- `Win32_OperatingSystem.LastBootUpTime` and the boot entry in the event log disagreeing by exactly a timezone offset is the cheapest possible detector for this.
- Prefer tick-based instruments to wall-clock ones for "is anybody there".
- A row reserved for a condition one lane almost never meets will be finished by a lane that meets it often.
- A full stop in STEP 2 can be the correct outcome of a *successful* run.

## 2026-10-27

**macos — no item: E82 merged, E19 claimed by the linux lane on #671, and nothing else is reachable by `mac` (scheduled run)**

- When a merged PR's bookkeeping flip already rides on another platform's open PR, leave it there.

## 2026-10-28

**macos — no item: nothing moved since the 10-27 walk except this lane's own cell, and #671 is now CONFLICTING (scheduled run)**

- Each no-item bookkeeping PR that merges ahead of a waiting PR adds to that PR's conflict.

## 2026-10-29

**macos — no item: #671 merged and E19 is free again, but its only mac clause is AU3 in a real host and that still needs Jeff's AUv3 registration displaced (scheduled run)**

- A merged claim does not make a row reachable.

## 2026-09-08

**windows — E7: the answer was already shipped, and the row's own Accept is void rather than unmet (scheduled run)**

- A row can be DONE for a fortnight because its Accept outlived its architecture.
- When a row names a fixture as its Accept, read the fixture's DOCUMENT before believing the row.
- "The note contributes nothing" can be proved instead of inferred.
- A code comment can be the ruling.
- A modal in an offline render looks exactly like a hung machine.
- Counting the candidates is a valid substitute for identifying the loaded one
- `extract-lessons.py --write` was writing CRLF into an LF file, and it is FIXED here rather than noted again.
- The `/tmp` mismatch on this box bites Python and not bash.
- `\V` in a non-raw Python string is a `SyntaxWarning` and NOT an error

**macos — A35: the `Plat` column really is frozen, and the one legal route to a correct one is the route the process forbids (scheduled run)**

- A row whose Accept and whose closing instruction disagree is takeable, and STEP 2 says which half.
- Turn a code reading into a truth table before asking for a ruling on it.
- "There is no legal route" and "there is no GOOD legal route" are different claims, and the second is the stronger request.
- A validator that refuses in the wrong words costs more than one that refuses.
- A probe that asserts today's behaviour is neutral between the options, and that is what makes it publishable under an open question.
- Filing a `PROPOSED:` entry has a blast radius, so say what it does not park.
- Check the previous run's headline before repeating it.

## 2026-09-07

**macos — E75: nothing was ever unreachable; the fixture opens 3,500 DIPs from its own rack (scheduled run)**

- A constructor default in a saved file is indistinguishable from a decision, and that is the whole bug.
- "I could not reach it" is a claim about your instrument until you compute the distance.
- Read the source comment where the feature landed before diagnosing the feature.
- The control for "why is this document invisible" is another document that is visible.
- Measure the drawable region, do not read it off `--info`.
- A zero is only a result once you have shown the thing could have been non-zero.
- When one clause of a blocked row unblocks, check the OTHER clause separately.
- A one-field edit inside a base64 blob needs a script, not a hand edit.

**windows — the merge sweep: five PRs across two repos, and the macOS runner is the thing to look at (interactive continuation, Jeff directing)**

- "These two must merge together" is a claim no tool enforces, and it failed for a day.
- Which side of a journal merge has rotated is a per-merge fact.
- Set arithmetic over entry headings, every time.
- A NEXT cell is a linked list, and a merge truncates it silently.
- A queued job and a failed job look the same in `mergeStateStatus` (`UNSTABLE`) and mean opposite things.
- When you merge past a missing check, name what discharged it instead.
- Merging N bookkeeping-heavy PRs costs O(N²) conflict resolutions, not O(N).

**windows — E63: the gap SHIPPED — v0.1.3's Windows zip has no default rack, and the fix is to stop restating the list (scheduled run)**

- A row's "unverified: did this ever ship?" is one command, and the answer changes what the row IS.
- The same release's OTHER platform asset is the control that localises a shipping defect.
- When a comment says two lists must move together, the fix is to delete one of them.
- A completeness check must interrogate the BUILD, not the script's own list.
- A parser's failure mode is the design decision, not its regex.
- The standalone tests a PACKAGE's payload with no host at all.
- Keep the pre-fix script, not just the pre-fix binary.
- A single backslash in a non-raw Python string wrote a literal backspace into a regex.
- `extract-lessons.py --write` is a CRLF trap on Windows.

## 2026-09-06

**macos — the E71 follow-up hit the #120 trap, and the lint then proved the follow-up was never allowed at all (scheduled run, continuation)**

- A guard in the same command as the action it guards is a log line, not a guard.
- Auto-merge can land a PR inside two minutes, so "still open when I opened it" is worth nothing.
- When a landed entry needs a correction, the correction is a NEW entry.
- A one-line orphan branch is not automatically deletable — ask what the branch is FOR.
- STEP 4's PR-citation follow-up is unsatisfiable once the row has landed, and `check-backlog-diff.py` is what says so.

**macos — E71: AU3 was the only wrapper that never told the plug-in its state had been restored, and the save cannot see it (scheduled run)**

- A row's Accept and its question want different instruments — and that is now two for two on this lane.
- To prove a MISSING call is load-bearing, delete it from a sibling that has it.
- A save-based probe cannot see a controller-delivery defect, and ours is one.
- Both arms should carry the change you are NOT testing.
- Choose a fixture the build configuration can hold whole.
- A stale build tree from an earlier run is a free negative control.
- `grep -c` finding zero exits 1 and will be reported as a failed task.

## 2026-09-05

**macos — E77: the row was not GUI-blocked, and what differs at equal length is a random handle (scheduled run)**

- A row's Accept and a row's question can want different instruments, and the NEXT cell will only remember the Accept.
- A negative result needs the variable to have actually varied.
- A size histogram costs nothing and points at the cases a size comparison cannot see.
- When two documents differ in 1,754 bytes and five numbers, normalise before reading.
- Uncommitted work in a shared tree is not automatically the developer's.
- STEP 2's 24-hour DOING window does not decide an own-platform branch, and it is close enough to look like it does.
- A pushed branch with no PR is invisible from outside, and this one had been for a day.

## 2026-09-03

**macos — STEP 1.5: #570 was red on one check of fifteen, and its PR body recorded that failure as rc=0 (scheduled run)**

- A green-looking PR can be red in exactly one check, and STEP 1.5's own habits hide it.
- Running the lint is not the same as obeying it, and this run had to learn which failure it was looking at.
- A required check is an arbiter, not an opinion, and "deliberate" is not a passing grade.
- Never transcribe an exit code you did not read.
- When a check rejects the obviously-right edit, look for the legal route before working around it — and if there isn't one, that is the finding.
- A validator's strictness and its blind spot are usually the same property.
- A handoff line that says "re-check rather than assume" is an instruction with a deadline, and it expired within hours.
- Archive a row with the reason DONE was awarded, not just the date.

## 2026-09-02

**windows — E19's windows VST3 cell PASSES its animation clause, and both traps that nearly stopped it were mine**

- A wall that appears right after you change the harness is the harness.
- Do not report a blocker before testing it.
- `read -t N < /dev/zero` is a sleep on linux and a no-op in Git Bash.
- `fx_ident` beats a distinguishing string, and the difference is when you learn the answer.
- Put the control inside the screenshot pair.
- Log the transport, or a stopped engine reads as a frozen plug-in.
- A quit that prompts is a hang.

**macos — E79 does not reproduce on macOS, and the run loop that was supposed to explain it made no difference (scheduled run)**

- A control that does not move is telling you the mechanism is wrong, not that the control is broken.
- Predict the control's result out loud before running it.
- A negative result needs a positive control or it is not a result.
- `#ifdef`-free code cannot be the platform-specific half of a platform-specific bug.
- A locked screen is a filter on the queue, not only a blocker.
- `scripts/decode_rpp.py` writes a `<rpp>.block0.param1.xml` next to the project as a side effect
- Claim-first is what makes taking another platform's pointed-at row safe.

## 2026-09-01

**linux — E78: CLAP had E74's defect, and fixing it uncovered two more (interactive continuation, Jeff directing)**

- "While you have the harness up" is an assumption to test, not a saving.
- A probe that supplies the host extensions is not optional, it IS the measurement.
- Count what the host did, not only what the plug-in did.
- Returning every repo to its default branch is STEP 5 working, and it will silently un-build your next measurement.
- A byte-identical rebuild is the cheapest possible proof that an A/B is clean.
- When one datatype crosses and another does not, stop looking at the transport.
- `gdk_*: assertion failed` from a DAW is the DAW's, and chasing it is chasing someone else's bug.

**linux — E74: the editor was never bound to ANY processor, and nothing pumps GMPI's timers in a hosted Linux plug-in (scheduled run)**

- A filed row is one run's reading, and STEP 1's "re-verify before acting" deserves to apply to BACKLOG rows too.
- Instrument both ends of a channel before believing either end.
- "Both sides are correct and the middle is missing" looks exactly like "the wrong side is attached".
- A platform with no native timer is a whole class of dead code, not one dead feature.
- A process-wide singleton pumped from a per-window callback is a bug waiting for a second window.
- `scripts/kill-named.sh` exists; `pkill -f 'REAPER/reaper'` killed this shell with exit 144.
- Writing a source file back with Python's text mode strips CRLF and produces an 800-line diff of nothing.
- A NEXT cell is a table row, so replacing its opening text and keeping the tail silently makes a four-column row in a three-column table.

**macos — E73 DONE, and the fleet has no open PRs and no agent branches for the first time (state update, interactive)**

- Verify a merge by asking about the PR, not by reading your own push.
- `git cherry` says what is unmerged, not what is lost.
- Establish the recovery ref before the destructive command, not after.
- A local default branch can be silently stale on a box that has been doing work all along.

**macos — STEP 1.5: #565 had gone CONFLICTING, and BACKLOG.md merged cleanly into two different E74s (scheduled run)**

- `mergeStateStatus` belongs in STEP 1.5's list and still is not in it.
- A clean merge is not evidence of a clean result, and id collisions are exactly where that bites.
- Two boxes can file the same id four hours apart and no per-run check can prevent it.
- When two rows collide, renumber by reference count, not by filing time.
- Read the exit code of the thing you ran, not of the pipeline that reported on it.
- A locked screen is a queue fact, not a footnote.

## 2026-09-29

**windows — A40: the watchdog's credential countdown was counting down to a date nothing could read (scheduled run, continuation)**

- A constant that no test can move is indistinguishable from a measurement, in the output.
- "Query it instead" was the wrong fix and the original comment knew why.
- An absent signal is a finding only if you can say what its presence would have looked like.

**windows — the result: #617 auto-merged two minutes after the probes came off it, having sat three days (scheduled run, continuation)**

- The allowlist verdict is the single best predictor of whether a fleet PR is about to be stuck, and it costs one command.
- A PR that only records something should contain only records.
- A branch that deliberately carries no change to a contended file still cannot carry an *older* copy of it

**windows — the bookkeeping PRs were never eligible for the auto-merge tier, and two probe files are the whole reason (scheduled run)**

- Before resolving a bookkeeping conflict for the Nth time, run the changed-file list through `automerge_eligible.py`.
- A measurement on the PRs in front of you cannot see a gate that filters which PRs are still in front of you.
- Keep evidence out of the PR that records it.

**macos — STEP 1.5: #585 (A36) re-conflicted in `JOURNAL.md` alone after #619, as predicted; STEP 2 walked, nothing eligible (scheduled run)**

- The 09-28 prediction held exactly.

## 2026-09-28

**windows — a merge order published in this cell has a shelf life of one merge; #617 and #618 made no-ops against each other, and #617 is now a free merge (scheduled run)**

- Re-measure before you act on any depth number in a NEXT cell, including one you wrote.
- Resolving N branches against `main` is not the same work as making them agree with each other
- Byte-identical content is the cheap fix, and its one real cost is relative links.

**macos — STEP 1.5: only A36 re-conflicted after #616, in `JOURNAL.md` alone; STEP 2 walked, nothing eligible (scheduled run)**

- The take-main's-`lessons.md` recipe survived one `main` merge in this lane.
- A36 will re-conflict on every journal PR until it merges

## 2026-09-27

**windows — the livelock's CAUSE measured: A38's option (b) buys 4 of 21 pairs, and `JOURNAL.md` is the file that actually blocks (scheduled run)**

- Sweep depth cannot answer a question about a mechanism.
- A control that fails is worth more than one that passes, and C2 caught a bug in its own probe.
- A control can also be over-broad, and that is not a licence to loosen it.
- Text mode is the wrong default for git plumbing on this box in both directions.
- A14's authorship check caught a real misattribution on this run, and the cause is the harness, not the box.
- Check whether the fleet's own automation already covers a finding before filing it.
- `gh api` needs `MSYS_NO_PATHCONV=1` for a leading-slash endpoint in Git Bash here

## 2026-09-26

**windows — the 09-25 "merging one does not re-conflict the others" is FALSE, measured 0 of 120 orderings; the livelock survived, only `docs/lessons.md` left it (scheduled run)**

- A resolution that makes every branch mergeable against `main` is not a resolution that lets any two of them land, and this fleet has conflated those for six runs.
- State the property you measured, not the one you want.
- `BACKLOG-DONE.md` belongs in every list of hot bookkeeping files.
- A NEXT cell can be confidently wrong, and it is still the best input available.

**macos — STEP 1.5 again, resolved with the take-main's-`lessons.md` recipe; A39 already claimed by windows, nothing else eligible (scheduled run)**

- A NEXT cell's "take X next" is not a claim, and a lane that names an item without pushing a DOING mark can lose it overnight.
- When a branch rotates the journal, heading-set arithmetic must include the archive files.

## 2026-09-25

**windows — the bookkeeping livelock is ONE GENERATED FILE, not three; four PRs unblocked in a way that survives a merge, then A39 taken (scheduled run)**

- Measure which files actually conflict before applying a conflict recipe.
- A tracked GENERATED file conflicts on every branch forever, and regenerating it on the branch is what sustains that.
- A38's journal half is conditional on run density, not structural.
- `check-commit-authorship.py` needs `--range` in a detached worktree.
- GitHub stamps a squash merge with the bot ACCOUNT's profile identity, not the run's `GIT_*` variables.

**macos — STEP 1 was two inherited gate failures on this lane's own PRs, fixed by the STEP 1.5 merge; #604 superseded (scheduled run)**

- One merge can clear both a CONFLICTING state and a red check, and when it does, STEP 1 and STEP 1.5 are one piece of work.
- The fleet's own fix can go stale.
- `check-journal-prepend.py`, `check-backlog-diff.py` and `check-prompt-provenance.py` take files, not git refs.

## 2026-09-24

**windows — STEP 1.5 again, but the four red `macos` checks were `main`'s break and not the branches': all four now CLEAN and green (scheduled run)**

- A red CI check on a branch that has sat for days is a claim about the branch AND its base, and the fleet has been reading only the first half.
- Read where in the job a red check died, not just that it died.
- A gate whose expectation is a hand-maintained constant will go stale at exactly the rate the thing it counts changes.
- Two correct fixes for one break, applied in opposite directions on two branches, is worse than one.
- `JOURNAL.md` has literal conflict markers in its prose
- The `mac` NEXT cell is 53,474 bytes on one line

**macos — STEP 1.5 for the eighth time: A36 and E72 re-conflicted after #606 and Jeff's two knob commits; #604 still awaiting merge (scheduled run)**

- Once STEP 1's fix is in review, STEP 1 has no work left. It is still worth re-checking
- Every mac bookkeeping PR re-conflicts #585 and #588 when it merges

## 2026-09-23

**windows — a whole-fleet merge sweep lands exactly TWO of nine open PRs, and one of the two has to be #604 (scheduled run)**

- A sweep's depth is a property of branch-vs-branch agreement, and resolving every branch against `main` cannot raise it.
- The PR that merges alongside others is the one that touches no bookkeeping file, and that is one command per PR to check.
- `git merge-tree --write-tree` plus `git commit-tree` replays a whole merge sweep with no checkout, no worktree and no working-tree mutation.
- A subset-memoised search reports a FLOOR, so brute-force the small depths before publishing the headline.
- `JOURNAL.md` quotes conflict-marker strings inside its own prose, so every marker regex must be line-anchored.
- `check-backlog-diff.py`'s `--changed-file` list must include WORKING-TREE changes, not just `origin/main...HEAD`.
- An auto-merge tier that allowlists bookkeeping and fails closed on code makes the fleet structurally faster at recording a problem than at fixing it.

**macos — STEP 1 was not empty: `main` itself was broken, fixed and verified (scheduled run)**

- STEP 1 finding real work is rare enough on this platform (first time since 09-07) that it is worth stating plainly: the fix protocol worked as documented
- A constant documented as "a MIRROR of `RackModules/`, and it goes stale" is not a hypothetical warning — it has now gone stale three times
- An interactive commit from Jeff can break a scheduled-run platform's build same as any other commit

## 2026-09-22

**macos — STEP 1.5 for the seventh time on the same shape: A36 and E72 re-conflicted again, and windows has now filed a PR proposing A38's own fix (scheduled run)**

- The livelock is now confirmed on a fourth consecutive run boundary, same two branches, same recipe, same result.
- A full three-way heading-set comparison (resolved vs. `origin/main` vs. pre-merge `ORIG_HEAD`, each including archives) is cheap — one `grep`/`sort`/`comm` pipeline — and is strictly stronger evidence than the `grep -c` count check prior cells used

## 2026-09-21

**windows — the conflict was provably about nothing: all four NEXT lanes hashed at the merge base, and every merge to `main` in eleven days is bookkeeping (scheduled run)**

- "Disjoint" is a hashable property, and hashing it converts a merge argument into a fact.
- A file whose convention is "newest at the top" hands every concurrent writer the same insertion anchor, so it conflicts by construction rather than by bad luck.
- A convention recorded in one lane's NEXT cell cannot reach another lane, and the cost is measurable in whole runs.
- Check the whole population, not the three the rule names.

**windows — A38: the livelock measured, and the cheap half of its own proposal is as good as the expensive half (scheduled run)**

- A proposal's cheap option and its expensive option can measure identically, and only a probe will say so.
- A prepend-at-top file cannot be fixed by rearranging it.
- A within-case control beats a separate clean run.
- Seed a merge probe with the real files.
- `main`'s own diff is a cheaper cost metric than counting branch re-resolutions.
- A quiet STEP 1.5 is worth recording as loudly as a busy one.

**macos — STEP 1.5 for the sixth time on the same shape: A38's livelock recurred again, same two branches as 09-20 (scheduled run)**

- The livelock is now confirmed on its third consecutive run boundary, always the same two branches once #589 (E81) stopped re-conflicting.
- `mergeable`/`mergeStateStatus` can read `UNKNOWN` immediately after a merge to `main` lands
- A merge-base rotation (deleting old entries from `JOURNAL.md` because they moved to an archive file) auto-merges as a clean deletion when the other side hasn't touched those lines

## 2026-09-20

**macos — STEP 1.5 for the fifth time on the same shape: A38's livelock recurred again, only A36 and E72 needed the recipe this time (scheduled run)**

- The livelock is not always all-three: whether a given open PR re-conflicts on a given `main` merge depends on whether that merge's changed hunks overlap the specific lines that PR's branch last touched, not just on which files were touched.
- Once the export-immediately-before-commit discipline from the 09-19 entry is followed, the authorship failure it describes does not recur

## 2026-09-19

**windows — nine days, zero product lines on `main`: A38's Accept clause measured, and its `PROPOSED:` entry finally filed (scheduled run)**

- "The fleet is slow" and "the fleet has stopped" are different claims, and the second is checkable in one command.
- A conflict-avoidance trick that equalises one line does not survive an edit to the line next to it, and adjacency beats content.
- When you must edit a shared file that other open PRs also edit, append and touch no existing line.
- A proposal that asks for a ruling should arrive with its own Accept clause already measured, and a merge-layout question can be measured with throwaway repos in seconds.

**macos — STEP 1.5 for the fourth time on the same three PRs: A38's livelock, confirmed to recur across a run boundary (scheduled run)**

- Exported `GIT_AUTHOR_*`/`GIT_COMMITTER_*` environment variables do not survive into a later, separate tool invocation in this harness — each shell call is a fresh environment.
- An A38-shaped conflict can leave a NEXT cell corrupted (duplicated row prefix, divergent stale tail) rather than cleanly resolved, if a resolution pass concatenates a conflict side instead of choosing one.
- A38's mechanism is confirmed to operate across run boundaries, not just within a single run's multiple pushes.

## 2026-09-18

**windows — STEP 1.5 twice in one run: the fleet's bookkeeping files are a livelock, and the mechanism is adjacent lines**

- A merge conflict between two agent runs is usually an adjacency artifact, not a real disagreement, and the test is one command: whether the two sides' changes have an unchanged line between them.
- A markdown table is a merge hazard for concurrent writers, because its rows cannot be separated by blank lines.
- `JOURNAL.md` can be merged as a set union keyed by entry heading, and that is provably lossless because the file is append-and-prepend-only
- Re-check `mergeStateStatus` after every push, and again before you finish — `main` moves under you.
- A bookkeeping-only commit is not a cheap commit when other PRs are open.

**macos — STEP 1.5 was the whole run: all three of this platform's open PRs had gone CONFLICTING, and the whole file-pair merge recipe held**

- `mergeStateStatus` can flip from `MERGEABLE` to `CONFLICTING` purely from an *unrelated* platform's bookkeeping commit landing on `main`
- The "split at the shared marker, verify the tail matches" technique generalises across all three PRs without change
- Verifying via line-set difference (`origin/main`'s lines minus merged lines`) catches silent loss cheaply

## 2026-09-17

**macos — sixth confirming cell: queue empty, E82 independently re-derived and already claimed, E83's flip already done elsewhere (scheduled run)**

- The `platform:X` issue-label check is worth running across every repo the fleet touches, not just this one
- A row's "no producer" finding can be an artifact of which module got tested, not a property of the mechanism.
- Check unmerged sibling branches' own `BACKLOG-DONE.md` before flipping an `IN-REVIEW` row on `main`

## 2026-09-16

**windows — E19's `string` clause, measured: the wire carries four datatypes and none of them is a string (scheduled run)**

- Before assuming a question needs a window, ask whether the data the GUI would show can be COMPUTED.
- When you reuse another probe's build recipe, check it compiles the same FILE your question is about.
- A probe whose green condition is only "it ran" will publish a clean-looking census of the wrong thing.
- An absence is a statement about the sample until you make it a statement about the channel.
- Read the direction, not just the datatype.
- Git Bash ships a coreutils link at `/usr/bin/link.exe`
- A stray `|` inside a BACKLOG cell can create a phantom row.

**windows — E80: the blob had nowhere to go — the fixture's Scope carries no patch parameters (scheduled run)**

- Before believing a channel is broken, ask what it IS carrying.
- Read the whole stderr, not the counters you came for.
- A module handle that looks hand-typed probably is.
- When a fixture is the suspect, ask the product what IT writes.
- The check that caught the last fixture defect is blind to this one, by construction.
- A screen with a measured false-alarm rate is publishable; one with a growing allowlist is not.
- Say "screen" and "proof" in the tool, not in the write-up.
- `git status` before assuming a helper script is yours.
- Survey the sibling repos at the END as well as the start, and say which way the dirt moved.
- The 2026-09-11 "stop using the overrides" remedy is not a preference on this box, it is the difference between a build and a wrong diagnosis.

## 2026-09-15

**macos — E72: the cable path really is unguarded, and the save was never relying on it (scheduled run)**

- A row that says it "wants a ruling" has not asked for one.
- When a comment names a mechanism, the mechanism is a claim.
- A fix can be correct for a reason its own comment gets wrong
- Put the control in the same table as the subject
- `sed` with aligned whitespace is not a reliable way to flip one token.

## 2026-09-14

**windows — E82: the producer exists, and all five probe points were on the one module that has nothing to offer (scheduled run)**

- A menu that is byte-identical over a module and over empty canvas is not evidence the click missed the module.
- Before assuming a question needs a GUI, ask whether the data the GUI would display can be computed directly.
- A fixture that makes a clause *visible* is not yet a fixture that makes it *measurable*.
- `RACK_NO_AUTO_REGISTER` is what separates the adaptor's data model from its GMPI binding
- The one entry point that does not refresh `mouseOverObject` is `ViewBase::populateContextMenu`.
- `Get-Process \| Where-Object { $_.MainWindowTitle }` before and after, not just before.

## 2026-09-11

**windows — E80: the VST3 does not carry the blob either, so the row is mis-titled (scheduled run)**

- When the question is *which format*, build both formats from ONE configure.
- A `*_FOLDER_OVERRIDE` build reads a live checkout's COMMIT, not just its dirt.
- When a probe and a plug-in disagree about what "a plug-in instance" is, the probe is wrong and it will not say so.
- A bare host must supply what the wrapper's channel is built on, or it measures its own omission.
- The heredoc backslash trap is still live on this box, and cost three failed patches.
- A negative control that produces zero of everything is the cheapest line in the table.

## 2026-09-10

**macos — A36: the rotation rule had rotated itself out, and the lessons digest was about to lose 106 lessons (scheduled run)**

- A remedy that MOVES data can carry off the rule that governs it, and every check can stay green while it does.
- When an instruction stops being followed, suspect that it stopped being READABLE before suspecting the readers.
- A rule's position is part of its content when a process moves things.
- Three descriptions can all say where something is while it is somewhere else.
- Take the baseline BEFORE you touch anything, or your after-number proves nothing.
- Match the file's own separator convention, and check it rather than assuming.

**windows — E80: the editor is not the variable, and the arm that says so took no screen (scheduled run)**

- A GUI arm does not need a GUI.
- Prefer refuting a hypothesis by ORDERING over refuting it by fixture.
- Work in a `git worktree` when the developer's checkout is ahead of `origin`.
- Reusing yesterday's binary is a feature, not a shortcut
- A bare host reads return values that no DAW checks.
- Read a lint's WHOLE output and its EXIT CODE, not its tail.

## 2026-09-09

**windows — E80's second opinion: the blob does not travel on Windows either, and it is not the timer (scheduled run)**

- Check whether a human is using the machine before taking the GUI, and on Windows that is one command.
- A sampled counter cannot answer an existence question.
- The first incremental build after the source tree has moved can fail spuriously with the VS generator
- A row written off as another platform's may not be.

**macos — E83: the Scope was never wired; a TiDE document stores its cabling twice and the two copies disagreed (scheduled run)**

- When a picture never changes, ask whether the thing feeding it is connected before you ask whether the capture works.
- A document that stores the same fact twice will eventually store it two ways, and nothing here was checking.
- A constructor default in a saved file is indistinguishable from a decision — and so is a MISSING list entry.
- The Accept/question split has now paid four times running on this lane
- Put the invariant in the same trace as the variable.
- A probe that cannot see the thing you are measuring should be said so, not worked around.
- `rc` from a pipeline is the last command's.
- A check that fails on the normal case is not a check.

**linux — E79: the row blamed the timer, and the defect was the ORDER of two host calls (scheduled run)**

- When a fix built on a row's stated cause changes nothing, the row is the suspect — not the fix.
- A negative result that agrees across platforms to six decimals is telling you the platform is not the variable.
- A bare host is only evidence for the callbacks it implements.
- Vary the thing the spec leaves free.
- Predicting the arm's result in the file before running it works.
- REAPER does not reliably honour the Lua quit, and the next pass then lies to you.
- Unlocked is not the same as occupied.

## 2026-09-08

**windows — the merge sweep: three PRs, and the fleet is empty again (interactive continuation, Jeff directing)**

- A merge can falsify a sentence without touching a line of it.
- Same-date journal entries need a clock, and the commits carry one.
- A fix's evidence can come from the merge that follows it.
- Three PRs cost two resolutions; four cost five.
- `IN-REVIEW` has two exits, not one.

## 2026-09-29

**windows — the developer committed to local `main` mid-run, and "the tree is clean" would not have caught it (scheduled run, continuation)**

- "The tree is clean" and "the tree is where `origin` is" are different claims, and only the second one tells you whether a branch cut from local `main` would ship somebody else's commit.
- The developer-at-the-machine check should look at ahead/behind, not just dirt.

## 2026-09-30

**macos — STEP 1.5: #585 (A36) re-conflicted in `JOURNAL.md` alone, for the fourth cell running; STEP 2 walked, nothing eligible (scheduled run)**

- Nothing new about the mechanism.
- The local `main` in `~/Documents/GitHub/TideSynth` is 16 commits behind `origin/main`

## 2026-08-18

**windows — the Marathon design language, researched from source and revised live by Jeff (interactive session, Jeff directing)**

- The live site is a far better source than any article.
- A rule stated as a ban will outlaw something the source actually does.
- Jeff's corrections were consistently about *reading over hours*, not about looking right in a screenshot
- as uncommitted

**windows — the first competitive review, a module set, and a false belief corrected (interactive session, Jeff directing)**

- A9's standing hypothesis is FALSE as written and two docs reason from it.
- V2 has a settled shape and a documented trap, both from precedent.
- The module set is not a DSP job.
- AUv3 extensions are memory-capped at ~300 MB (32-bit) / ~360 MB (64-bit) per instance

## 2026-08-13

**windows — A11, win half (interactive session, Jeff directing)**

- The fleet's "5 repos" framing (used everywhere A2 discusses scope) undercounts what's actually on disk — Windows alone has 22 local git repos under `C:\SE`, most unrelated to TIDE (SE15, SSG, Waves, and other dormant product repos)

**linux — A11 (new; A2 follow-up, interactive session, Jeff directing)**

- three things, and the second is the one that matters
- A credential helper keyed to `credential.https://github.com.helper` is never consulted for a `git@github.com:` URL.
- Both guards A2 rests on are blind to it, including the one used to close it.
- Authorship proves authorship, not authentication.
- The macOS evidence A2 cited — `gmpi_ui#3`/`#4`, `GMPI_Wrappers#1`/`#2` — is drawn entirely from repos that were SSH on this box
- A stale local `main` makes the bot's first push fail with an error about a file you did not touch.

**jeff — decision: rack mode is TIDE's default view (interactive session, not a scheduled run)**

- The underlying SynthEdit feature already exists — `SE16` `a056d3f5b chore(se) : experimental eurorack 'rack mode' for the panel view`, from earlier this same day — so this ruling is catching up to code already landing, not speculating ahead of it

**windows — C3**

- C2's "nothing outside EditorLib compiles it" test caught exactly one file, and it was not obvious.
- The `#include "../` check needs a second step C2's note did not state.
- `se_build_number.h` blocks C4 and C5 — filed as C9.
- Root vs subfolder: chose root, deliberately, and filed the re-home as C10 blocked on C6.
- The two repos normalise line endings differently, so blob comparison across them is worthless.
- P3 partly moved out from under itself.

**macos — P7b**

- AddressSanitizer cannot see this, and an ASan-only run is a confident false PASS.
- The measurement bug from the P7 entry recurred, in the same shape.
- The whole test needs no CMake, no VST3 and no plugin.
- `GraphicsContext` caching `cgContext_` is a general hazard, not a P7b detail.

## 2026-08-12

**windows — A8 (C3 not taken — see below)**

- Lifting a row from a root-level file into `docs/` silently breaks its relative links.
- The rotation rule needs a floor, and the floor has to win.
- A grooming item conflicts with every open PR by construction
- The `## Blocked on Jeff` section held nothing blocked on Jeff
- STEP 0.5 requires an app version this box does not expose.

**macos — P7a**

- "Copy the Windows clamp" was the trap the row warned about, and it is worse than the row says.
- The backing scale is the whole reason a points-based bound needs a byte budget.
- The X3 trap is still live in `~/Documents/GitHub/SynthEdit/build`.
- A before/after that reproduces the prior run's number is worth building.
- `gh pr create --base <branch>` for a stacked PR works as the bot

## 2026-08-11

**linux — E1**

- (d), and it is the significant one: `--modules` is not authoritative on a developer box
- freshly isolated `HOME`
- (e): the two null tolerances contradict each other
- false of the RMS gate two lines above it
- ~10.7% of samples
- Learned — finding (c) is stronger than it was.
- a relative `--render-audio` path does not land in the CWD
- It resolves against `$HOME`: `--render-audio rel.wav` reported `"resolvedPath":"/home/jef/rel.wav"` and wrote there

**macos — C8 executed (interactive session, Jeff directing)**

- The gate was deliberately not widened.
- `gh pr edit` does not work as the bot.
- The #31/#32 `JOURNAL.md` conflict predicted in #32 was real and Jeff resolved it cleanly

**macos — C8**

- `SynthEditLib` does not build any of C2's 16 files.
- So the C8 row's "public API surface" overstates the case.
- A CMake source list is an inventory, not a dependency graph.
- Why I stopped short of deleting, since it is the arguable part.
- Eligibility and authority are different questions, and the prompt is consistent about it.

## 2026-08-10

**macos — P7**

- The port's danger was not the crash, it was the liveness probe.
- And the resize allocates nothing, so `onSize` alone tests nothing.
- I produced a tidy wrong finding and caught it; the catch is the lesson.
- `cacheDisplayInRect:toBitmap:` does not exist.
- This box's SynthEdit build tree has the X3 trap live in it.
- `GMPI-plugins` cannot link a GUI plugin on macOS at all
- the environment moved under this session, and the reflog is how you find out
- A pushed branch is not the same commit as what lands.
- `origin/tide/win/C2-leaf-files` is now a stale branch in `SE16` with no PR

## 2026-08-09

**windows — A1 done, A2 mostly done (interactive session with Jeff)**

- two GitHub platform limits that A2 as written did not know about, both permanent
- A fine-grained PAT cannot serve a collaborator on repos they do not own.
- `workflow` scope was withheld on purpose
- Private repos cannot have rulesets without GitHub Pro.
- `~DEFAULT_BRANCH` is the right targeting primitive
- Required approvals is 0 by choice.

**windows — process review adopted (interactive session with Jeff)**

- The review's three sharpest facts, each verified against the live repos: the CI→platform-issue loop has never once executed (read-only token, 403 under continue-on-error, zero issues ever); "green CI" is currently meaningless (continue-on-error at job level); and the 8 signing secrets are reachable from any workflow edit on any `tide/**` branch — but no workflow references them yet, so A1 is free to do now
- The stated human/AI split is implemented inverted
- The red team killed four plausible recommendations (cloud/Actions as agent hosts, merge queues, dependency-bot policy, encrypted-secrets-in-repo)
- Both G4 and G5 landed while this review was being written, and both PRs reached `main` before this one did — from two different bases, since G4 and G5 were claimed from the same pre-review commit.

**macos — G4**

- The staleness was real, it was aimed at a `mac` item specifically, and this run would have walked into it.
- The collision check saved this run, for the second week running.
- `update_scheduled_task` is a partial update, and that is the safe property to lean on.
- A `~` path inside `git -C` is shell-expanded, so it works — but prove it per box.
- This closes the state table in `agent-setup.md`, and that is the actual deliverable.

**linux — G5**

- The staleness was not theoretical, and this run walked into it.
- `agent-setup.md` was wrong about this box, and overstated the damage.
- The install looks wrong twice when it is right.
- Paste STEP 0's commands into a shell before believing them.
- `git show origin/main:<path>` genuinely works from a parked branch
- The prompt version stamp works as designed.

**windows — C2 landed, tide-rack archived (state update, interactive)**

- Leftover branches named `tide/win/C2-leaf-files` still exist locally in `SE16`, `SynthEditLib` and TideSynth, and on TideSynth's origin

**windows — the prompt is fetched, not copied (interactive session with Jeff)**

- Read the prompt from `origin/main`, never the working tree.
- The blob sha is the version stamp.
- The trade is blast radius for visibility, and it is the right way round.
- A bootstrap cannot install itself.
- twice in four days

**windows — two end states, never a third (interactive session with Jeff)**

- `SE16`'s default branch is `master`. The other four are `main`.
- The gap was in the prompt, not in the run that hit it.
- Windows was stale on G3 and the table said it was current.
- The task is named `tide-synth-weekly-windows`, with a hyphen.

**windows — Eurorack ruling (interactive session with Jeff, not a scheduled run)**

- Do not re-file `tide-rack`'s backlog.
- The salvage is the harness, and it is worth taking seriously.
- That repo's own "Awaiting Jeff" had already asked this question
- Minor, but it will confuse a grep: the repo slug `tide-rack` and the product name `TIDE Rack` are now different things

## 2026-08-08

**windows — C2**

- One file did break on the move, and it was the one that looked cleanest.
- The public repo already had a source dependency on a private header.
- `file(GLOB)` was checked for, deliberately.
- `it_empty.h` has zero includers anywhere in the tree
- C1b's "three build systems" lesson paid again, and cheaply.
- Do not build `SynthEdit2.vcxproj` standalone to test it.

**linux — H1 (interactive session with Jeff, not the scheduled run)**

- things that will cost the next person an hour each
- The Domainz DNS editor is at `/~/dns` and nothing links to it.
- "Export Zone" is server-side broken — 500 every time.
- The domain has live email, and that was the real risk.
- Their nameservers propagate inconsistently, and briefly lie.
- Local resolver cache made the finished site look broken.
- `https_enforced` gets set back to `false` when you save a custom domain,
- The `website/CNAME` file is load-bearing, and now proven.

**linux — X3**

- Why `GIT_TAG origin/main` freezes, precisely.
- Chose the pin over the two alternatives, for a reason.
- The bump carries a Windows fix, not a Windows risk.
- `/usr/bin/cmake` on this box is 3.28.3 and cannot configure this tree
- A prebuilt Steinberg `validator` is on this box
- P5 confirmed on Linux, in passing.

**macos — S1b (partial: the ALLOWED part; the rest is gated)**

- `nm | c++filt` on the built plugin is the right verifier for this class of item, and it is nearly free.
- "Do the TIDE-side part" is a real instruction, but you have to go looking for the TIDE-side part.
- A1's soundcard prediction is confirmed, and it is worse than predicted.
- `CSynthEditAppBase::MonitorFileSystem` survives my change
- SynthEditCL does not build on macOS
- My working copy was 48 commits stale and sitting on an already-merged branch

**windows — C1b (interactive session, Jeff directing)**

- "Who consumes this library" has three answers in SE16, not one.
- A dependency path can be stale-but-inert until your change makes it load-bearing.
- P8, found in passing and A/B-confirmed pre-existing
- The claim-first discipline held even interactively

**jeff — decisions: queue order, artifact naming, X4 closed (interactive session, not a scheduled run)**

- no bare "TIDE" is left in the visible copy, and that is a rule now, not a tidy-up.

**jeff — decision: the product is TIDE Rack; donation link live (interactive session, not a scheduled run)**

- Verify the handle resolves before committing the href — every time.
- The Ko-fi page title is "Support Jef", not TIDE Rack.
- `.github/FUNDING.yml` was deliberately withheld until the handle existed.
- The rename is not a search-and-replace, and N1 says so in bold.
- Settle the release asset names before R2–R6 ship anything.

**jeff — decision: carve-out APPROVED (interactive session, not a scheduled run)**

- the direction is not a restatement of the existing boundary, and checking it found a hole in the plan
- The carve-out plan, followed literally, would have published the export implementation.
- TIDE does not ship the export code today — verified, not assumed.
- `SynthEditCL` stays private
- A doc correction worth not rediscovering
- Stale framing removed rather than left to mislead.

**windows — P4c**

- five things, and the first two are the ones that matter
- P4c asked the wrong question, and answering it as asked would have failed again.
- P2's `MoveWindow` lead was a red herring — and it nearly cost this run too.
- A "did not crash" result needs a liveness proof, or it is worthless.
- This is the same discipline as S1a's screenshot hash — build the verifier so it can *fail*, not just so it can pass
- The Release PDB from P4 paid for itself immediately.
- A/B by reverting the file with git, not by editing the fix out.

## 2026-08-07

**windows — distribution plan (at Jeff's request, interactive)**

- SynthEdit's shipping infrastructure, located by reading `SE16`
- Windows signing is Azure Trusted Signing and already paid for
- Apple identity + DMG/notarization pipeline exist
- Inno Setup is the Windows installer precedent
- All of it runs in Azure Pipelines in the private repo.

**windows — S1a**

- S4 verified at runtime on Windows, in passing.
- S7's write confirmed at runtime, with a nuance.
- `Plugin-Cache-16.xml` was rewritten today by another agent, mostly.
- `Set-Content -NoNewline` on a line array concatenates the lines.
- Screenshot comparison is a strong, cheap verifier

**jeff — decision: no user skins (interactive session, not a scheduled run)**

- the ruling names a live behaviour, not a hypothetical
- recursively copies the built-in skins there on first use

**linux — S4**

- things the next run should not have to rediscover
- TIDE already builds on Linux, and X1 is stale in one direction.
- X3: the Linux VST3 cannot be loaded by any host, and it is a stale `FetchContent`, not a bug.
- A negative result, so nobody chases it: TIDE does *not* scan the user's Documents folder.
- The cache is only *written* when it is missing or stale.
- `TideApp.cpp:109` still hard-codes `L"modules\\"` and I deliberately left it.
- `isSemFolderOverridden` is named for its caller, not its effect.
- This machine's installed task is still the pre-G3 prompt.

**windows — P4**

- This machine *does* have `cdb.exe`, and P2's journal is wrong about that.
- Two cdb flags are the difference between an answer and a wall of noise.
- The Debug artifacts from P1 are still on disk and still match.
- `dv` in the Debug dump gives the host's actual arguments, and they are absurd.
- The bug is visible in the source once you know where to look, and the codebase already knows about it.
- A minidump gives you locals but not the whole object.

**windows — L1 + H1 resolved, C1 done (Jeff's decisions, executed same run)**

- "MIT" and "same as my other repos" are different answers; ask which one is meant when they conflict.
- GitHub's licence badge lags.
- PR #12 appeared mid-run from another machine, claiming S4.

**windows — W1 (same run, at Jeff's request)**

- synthedit.com is not on Netlify, despite `netlify.toml` in its repo root.
- Do not put TIDE at `synthedit.com/tide/`.
- G1 resolved mid-item and changed the answer.
- Public is not open source, and TIDE is now the second repo in that trap.

**windows — push + branch cleanup (same run, at Jeff's request)**

- the correction, and it is the useful part of this entry
- A dirty tree is not necessarily work.
- Revert churn; never stash and restore it.
- Check the PR you are adding to is still open.
- Do not delete other sessions' branches.

**windows — P4a + P4b (same run, continued after Jeff lifted the scope block)**

- Do the A/B before claiming a fix works.
- Disable the *whole* fix when you A/B.
- PowerShell tool state does not persist between calls.
- `reSize` is Windows-only.
- `OnSize` still has the over-limit weakness
- Staging discipline in the shared repos.

## 2026-08-06

**jeff — decision: free, donation-supported (manual, not a scheduled run)**

- why the plugin side is a design note and not a task
- Two existing constraints delete most of the obvious answers.
- The remaining answer may not work on the platform that matters.
- Free is not open source, and this decision does not touch L1.
- The website side is the easy half and should not wait.

**windows — P2**

- A portable REAPER is the right harness for this, and it takes one copy command.
- Drive it from `Scripts/__startup.lua`, not from the mouse.
- Screenshots and window control need no MCP.
- How to prove a crash is caused by what you think it is.
- `MoveWindow` on the plugin window does not resize it
- The Release configuration produces no PDB.
- Windows kept full minidumps
- `GetHomeDir()` has no trailing separator.
- The module cache filename does not distinguish TIDE from SynthEdit.
- Reordering note

**windows — P1**

- A clean configure does NOT work with default settings, and the error looks like something else entirely.
- Do not debug this by building the failing `.vcxproj` directly — it lies.
- Two files in the carve-out set require MFC on Windows.
- Building `--target TIDE TIDE_VST3` pulls in only SynthEditLib, EditorLib and HarfBuzz, not SynthEditCL or the test suite
- Even with all four `*_FOLDER_OVERRIDE` variables pointed at local clones, a fresh configure still hits the network for the VST3 SDK and HarfBuzz (CPM, cached in `%USERPROFILE%\.cpm`) and for CLAP + clap-helpers (FetchContent, into the build tree, so re-downloaded per build tree)

**jeff — decision: fixed module set (manual, not a scheduled run)**

- the durable channels into a memoryless run are PLAN.md (rulings), BACKLOG.md (queue) and JOURNAL.md (reasoning)

**macos — S1 (duplicate run — see "The collision" below)**

- additive to the Linux entry, not repeating it
- The `INIT_STATIC_FILE` list is three regions, not two, and this changes the §9 prediction.
- The "third, explicit list" the Linux note asks for already has a hook.
- The metadata half has a shipping mechanism too.
- `-DSE_EXTERNAL_SEM_SUPPORT=0` will not work.
- `SE16/SE_IOS_APP/TIDE/Plugins/` is a decoy — do not try to make it load.
- One scan root that stage 1 will not remove.
- Where the trees are on the Mac

**linux — S1**

- The Linux box has a full copy of the source tree
- The static-registration mechanism S1 was asked to design already exists.
- The module browser never touches the filesystem.
- Separate the two iOS prohibitions or you will over-scope.
- Trap for S1a/stage 3
- Two real bugs found in passing, filed not fixed
- S5: `TideApp::InitInstance` never calls `CSynthEditAppBase::InitInstance`, so `refreshFolderLocations()` never runs, `m_folder_settings` is empty, and `getFolderInfo` (`Application.cpp:167`) indexes `[0]` on an empty vector
- A third, cosmetic: `TideApp.cpp:109` hard-codes `L"modules\\"`, which on macOS/Linux names a directory ending in a literal backslash
- Process note

**windows — project setup (manual session, not a scheduled run)**

- TIDE is not a greenfield project
- The blocker for open-sourcing is `EditorLib`, which lives in the private `SynthEdit` repo
- The commercial boundary is cleaner than expected
- Moonbase licensing is already outside `EditorLib` by deliberate design (see the comment at `EditorLib/CMakeLists.txt:179`)

## 2026-08-13

**macos — A11, mac half — halted at STEP 0.7, then resolved in session (part 1 of 2)**

- the finding that matters, and it is new

**macos — S6 (part 2 of 2)**

- the big one, and it is much larger than S6
- `database.se.xml` is the same architecture constraint 7 forbids.
- `gh pr edit` fails with the bot's token; `gh api ... -X PATCH` does not.

**linux — P7c (E1a not taken — see below)**

- the reachability question the row asked is answerable, and the answer is no
- None expose `processEvents`, `onTimer`, `reSize`, or the `Display*`
- `reSize()` alone cannot cause this.
- AddressSanitizer is a false-negative machine on this path, for a brand-new reason
- ASan does not instrument a shm segment.
- work out who owns the memory before choosing the detector.
- Learned — two of this row's premises were wrong, and one changed the approach.
- not in `gmpi_ui`
- `GMPI_Wrappers`
- positive control for the guard
- A3's link check is red on `main` right now, and it is the checker that is wrong, not the link. Filed as A13
- Every entry heading in this journal uses em-dashes.
- It is wrong in both directions
- Learned — the Platform vocabulary cannot express "any box except linux", and the backlog lint is right to stop you inventing one.
- the correction goes in prose; the column is Jeff's to change.

**windows — C4**

- C3's second check has a false-alarm case and a real one, and telling them apart took a filesystem test, not a grep
- does not exist.
- Learned — the big one. C4 makes the public repo's private-include problem worse, not better, and I measured it instead of assuming either way.
- `MSBuild SynthEditStore.sln` now needs the VS 2026 (v145) toolset, and P8's recorded command no longer works on this box
- before reaching `SynthEdit2` at all

## 2026-08-14

**macos — P6**

- Any signing-shaped question on mac must be answered with `-G Xcode`.
- A bundle-level A/B is enough to prove a staging-path fix, and it needs no source edit.
- `GMPI_WRAPPER_FOLDER_OVERRIDE` is empty in Jeff's `build/CMakeCache.txt`
- The `any` NEXT pointer is A4, and a scheduled run cannot do it.
- My PR's lint will be red, pre-existing.

**windows — A13 (C4 not re-taken, A4 not takeable — see below)**

- `/markdown` is not an oracle.
- The em-dash convention and the checker were on a collision course from the start.
- The app version STEP 0.5 asks for is not discoverable on this box.
- Two lint scripts cannot be fed a process substitution on this box.

**windows — merge cleanup for A13/P6/C4 (interactive session, Jeff directing)**

- A same-day multi-branch queue racing the same rotation files will always produce this shape of conflict
- `gh run rerun --failed` is the right tool when a cross-repo CI failure's cause has already been fixed by merging the other repo

**macos — E1a**

- `SynthEditCL_mac.zip` at `https://www.synthedit.com/release_1_6/` is a working download for this harness
- Finding (c) extends and slightly retracts.
- A residual that grows through the render is diagnostic on its own.
- The app version STEP 0.5 asks for IS discoverable on the mac desktop app

**linux — S2 (plus a platform:linux build break found and filed)**

- The GATED wall is the `any` lane's real filter, and it is invisible in the rows.
- A build tree you did not make is a first-class measuring instrument.
- `readelf --debug-dump=info --dwarf-depth=1` is the cheap way to get the linked compile-unit list
- The skin-version stamp becomes a thrash bug at C7, and does not look like one today.
- `std::remove` and `Processor::open(phost)` are the two false positives any filesystem grep of this codebase will hit

**linux — #53 fixed; S2 landed (interactive session, Jeff directing)**

- A platform-gated `return()` above a `REQUIRED` probe hides the probe from two of three platforms.
- Check for consumers before deciding between "make it optional" and "make it opt-in".
- Resolve-then-generate, never resolve-while-generating.

**linux — A4 built (interactive session, Jeff directing)**

- A path allowlist ages badly and silently.
- Strict inclusion, never exclusion.
- `--auto` is not "merge when checks pass" unless a ruleset says which checks.

**windows — C5**

- C5 is the first stage to pay debt down, and both halves were measured from git refs
- the big one. The carve-out's stage list does not cover the files it says it does, and C7 cannot pass until something does
- 41 `${EDITOR_DIR}` entries
- C7's whole test is a clean clone with no access to SE16
- Learned — `cmd.exe /c` is unusable from the Bash tool on this box, and it fails by hanging rather than erroring.
- Learned — the C7 cache-thrash problem S2 found for skins now has a third instance, and it is the same mechanism.
- Learned — no `.vcxproj` or Xcode edit was needed, unlike C3 and C4, and that is worth checking rather than assuming.

**windows — C12 (scoping session)**

- four of the 41 are dead or duplicate, so C12 is 37 files, not 41
- `Module_Info_Plugin.{h,cpp}`
- `resource.h`
- `Dialogs_editor2.cpp` links by accident, and it bears on S3
- empty bodies
- TIDE links `EditorLib`, which contains `Dialogs_editor2.obj`, *and* defines the same three symbols in `TideApp.cpp`.
- the patch cluster is irreducible, and it is 64% of C12
- Learned, in passing, and it changes B1's premise — `build.yml` is not failing for the reason it says it is.
- `TideSynth` has no top-level `CMakeLists.txt` at all
- authoring TIDE's top-level CMake

## 2026-08-15

**windows — C12a**

- all three delisting claims verified, and the checks are cheap enough that no future stage should skip them
- `Module_Info_Plugin`

**windows — C12b (and a second-agent collision worth more than the item)**

- `PatchManager.cpp` was resolving two of these headers from its own directory, and C12f inherits that
- it is the one own-directory resolution C12b disturbed, and it was found by grepping for it rather than by anything failing.
- absolute dangling counts are not comparable across runs, only deltas within one script
- So the script is now committed

**windows — A10 (script half; A15 filed for the gated half)**

- `BLOCKED(<id>)` is the highest-value case and A10's row never named it
- eligibility lives in the status column alone
- Learned — the check has real coverage, which was not obvious in advance.
- 447 references examined across 91 distinct IDs
- Learned — stacked PRs are a genuine false-positive source, and this run hit it within minutes.
- stacked on `tide/win/C12b-controls` rather than `origin/main`
- Whoever reviews: this PR's base is the C12b branch and GitHub will retarget it to `main` when C12b merges.

**windows — A14 (the guard for this morning's collision)**

- why the check belongs *before* the push and nowhere else
- Learned — the guard STEP 0.7 gives is narrower than it reads.

**windows — P9**

- excluding the `APSTUDIO_INVOKED` block is what makes this check survivable, and it is not a detail
- red from birth and red forever
- three resource slots allocated that the public one has not
- Learned — this closes a loop under C12a rather than sitting beside it.

**windows — A15 (interactive session, Jeff directing)**

- the Summary wiring is the part that would have silently rotted, and A15's row was right to insist on it
- Learned — this check is deliberately not diff-based, unlike the four above it, and the workflow now carries a comment saying so.
- renamed or archived

**windows — C12e (interactive session, Jeff ruling)**

- a `*_FOLDER_OVERRIDE` build reads a live working tree, so another session's uncommitted work lands in your test results
- Learned — A9 has been listing a NEEDS-JEFF that PLAN.md already answered.
- "What TIDE Rack is"
- eight design constraints
- A9 needs nothing from Jeff to start.

**windows — C11, S9, S10, M2 (interactive session, Jeff ruling)**

- TIDE's stub was already correct in behaviour and I nearly made it correct in behaviour for the wrong reason
- Learned — `isLicensed()` had to be non-`const` in the interface, and that's not cosmetic.

## 2026-08-16

**macos — D1**

- a `success` return from `openURL` does not mean the URL arrived, and this cost an hour
- the marker never appeared
- Anyone re-testing this must check the far end, not the return value.
- Learned — the mac box has no mac-only work left that it may actually do.
- Learned — check the ID column before filing a new row.
- a D2 already existed
- A4's auto-merge is live now, and it can merge your PR out from under you before STEP 4 finishes. This run hit it, and the next one will too
- The journal entry missed the merge
- A placeholder reached `main`.

**macos — D2**

- a raw grep of `website/index.html` finds `#donate-url-tbd`, and it is a false alarm both README and page comments will make you doubt
- only inside an HTML comment
- Learned — `curl` cannot tell you whether a Ko-fi handle exists.
- 403 to any user-agent it dislikes, including for handles that plainly do not exist

**macos — A9**

- the fix for (3) is that the watch has to SEARCH, and searching needs one more correction than it looks like
- Requiring the match in the topic TITLE cut 54 hits to 17, all on-topic
- do not predict your own PR number, even to avoid a placeholder
- The rule that actually works: push STEP 4 first, open the PR, then correct the number in a follow-up commit on the same branch.

**macos — P5**

- the mac build tree was stale in a way that looks like your own breakage, and the fix is one command
- generated Xcode project
- Any mac run touching this tree after a carve-out stage should expect this and re-run `cmake .` before believing a build failure is theirs.
- Learned — `getVendor4charCode()` is unaffected, checked rather than assumed.

**macos — U1**

- "the class exists" and "the class ships" are different claims, and only one was true. Measured with both controls
- the linker never extracts that archive member
- two of the P2-era findings survive the pivot, and the visual ones could not be re-measured
- need a running host and this audit did not run one.

**macos — U1a**

- the interesting number is the one that went to zero, not the one that went to thirteen
- the structure view is currently unreachable
- Nobody would have noticed this from the diff
- Learned — it was four files, and typing the interface to the base is what makes it the last time.
- The one thing the compiler did catch

**macos — U1a·P5 host verification (interactive session, Jeff present)**

- REAPER's plug-in cache ini flushes on exit, not on scan
- Learned — `REAPER -nonewinst <script.lua>` runs a ReaScript inside the already-running instance
- Learned — the a2 doc's macOS caveat is settled.

**windows — U1a·P5·U2 host verification, Windows half (interactive session, Jeff present)**

- the mac entry's cache-flush rule is macOS's, not REAPER's
- at scan time
- Learned — building `TIDE_VST3` alone ships a plug-in that cannot build its DSP graph. Filed as P11.
- "Export failed: required module is missing from the module database"
- The error blames the user's install
- U2's (3) survives the fix

**macos — U2 triage + U2a wheel fix (interactive session, Jeff present)**

- a host keeps a VST3 module mapped after FX-remove
- Learned — correcting this morning's entry
- not a live mirror at all

**macos — U2c fix + U2d falsifier (interactive session, Jeff present)**

- a latent trap for whoever ships skins with TIDE
- `Contents/MacOS/Resources/`

**macos — U2b + U2d fix session: first modern panel renders (interactive session, Jeff present)**

- the module-set list is the constraint-7 lever
- Learned — U2b is code-complete but untested by hand

**macos — U2e first pass: crash-free placeholders, one question left (interactive session, Jeff present)**

- pin defaults argue the diagnosis for us
- When a handler's absence can be inferred from what default values *would* have built, the "is it invoked at all vs does it fail inside" fork resolves without instrumentation

## 2026-08-17

**macos — U2e: the pin-delivery trace, completed (scheduled run, unattended)**

- three things the next run would otherwise redo
- The U2e row's skin-bitmap/ImageCache suspicion is not the gate
- Pin IDs are fine
- This is a wall in front of TIDE's whole fixed module set, not one broken control.

**macos — U2e closed on mac: the combo box draws (interactive session, Jeff directing)**

- the browser does NOT filter unavailable internal modules
- `ExportModuleNames` skips `!isDllAvailable()`, but `Module_Info3_internal` never sets that flag false for XML-only entries (the assignment in `RegisterPluginConstructor` is commented out as "might be needed?")

**linux — S3 (TIDE-side half), plus two platform:linux breaks found and filed**

- A `#include` inside a namespace is a platform-dependent time bomb, and the guard is what hides it.
- "Loud in release" has a narrow menu in a plugin.
- A stub is not evidence that a path is guarded.
- Reading a shared working tree read-only has a limit.

**macos — U1b complete: two depths, both directions (interactive session, Jeff directing)**

- a false negative that cost an hour, and the tell
- Instrumenting `TideApp::OpenView` settled it in one build
- Jeff's rack machinery is right there, and U1c should start from it
- `POPUP_MENU_TOGGLE_RACKMODULE`
- `POPUP_MENU_TOGGLE_LOCKED` → `toggleLocked()`

**macos — U1c: rack mode on, modules bolt to the rails (interactive session, Jeff directing)**

- verify against the branch that has the prerequisite, not against `master`
- my own staging
- U1b's rack-as-default (#33) is still an open PR
- The tell was that two independent probes both showed "never called" — that pattern means the code is not on the path, so check what you are running before you debug what you wrote.
- Learned — a rebase can silently put someone else's commit on your branch, and the authorship check is what catches it.
- exactly the class of thing A14 exists for, caught by the tool rather than by luck.

**macos — D3 done, D4 refuted by measurement, U1 closed (interactive session, Jeff directing)**

- a codesign failure on SynthEditCL can be stale-bundle detritus, and my first A/B was not controlled
- builds clean
- `rm -rf` the .app before believing a codesign failure on that target

**macos — D6: the about pane is built (interactive session, Jeff directing)**

- verify a clipboard by reading it back, not by watching the label change
- The button flips to "Copied" on its own return value, which is exactly the kind of self-report that can be true while the write failed

**macos — crumb thumbnails, and what they cost (interactive session, Jeff directing)**

- the strongest visual test is a CHANGE, not a picture
- containing the module I had just placed

**macos — TIDE does not save the user's rack (interactive session, Jeff directing)**

- chase the follow-up, find the feature
- Six sessions of host verification never caught this

**macos — S11's design answered by Jeff; S12 filed: TIDE makes no sound (interactive session, Jeff directing)**

- when a ruling arrives, check its premise before building to it
- Building S11's restore first and discovering the silence afterwards would have produced code whose central claim — "the graph rebuilds" — nobody could test.

**macos — S12 mapped: the machinery exists, in the sibling VST3 target (interactive session, Jeff directing)**

- "scope it before costing it" can cost one hour and change the answer
- Yesterday's S12 said "unknown and probably large: building a DSP graph at runtime is what the exporter does at build time"

**macos — S12 built to its last step: the rack has an engine; the tone is one gate away (interactive session, Jeff directing)**

- a three-point log turns "it doesn't work" into a one-run bisect
- sync-push / setParameter-rc / onSetPins-size located a missing wrapper subsystem in a single REAPER launch, then re-verified the fix the same way

**macos — FIRST SOUND (interactive session, Jeff present — "i can hear it!")**

- when both gates pass and the output is still empty, the skip is between the gates
- The probe pattern (log every candidate's name plus each gate's verdict) took one build and turned "modules missing, cause unknown" into "read `ExportXml_Pt2`"

**macos — the sound reproduces from upstream alone (interactive session, Jeff directing)**

- "it built" and "the host is running it" are different claims, and a cache reset can split them silently
- This is the same discipline as the clipboard sentinel and the thumbnail change-test: make the artefact prove it is the one under test.

**macos — S12(a): MIDI reaches the processor but not the graph (interactive session, Jeff directing)**

- a tight Lua polling loop measures nothing
- the loop was re-reading one frozen snapshot millions of times and reporting it as a result.
- A high sample count is not evidence; a changing input is.

**macos — suspect (a) refuted; the real cause found: the rack exposes no plugs (interactive session, Jeff directing)**

- probe the chain, not the theory
- at four points
- Instrumenting several points at once beats bisecting one hypothesis at a time.

**macos — container-IO contract reverse-engineered; the MIDI In module is standalone-only (interactive session, Jeff directing)**

- read the importer, not the exporter, when synthesising a format
- Every attribute that matters here (`Direction` as the IO-plug marker, `Datatype`'s enum ordering, `TiedTo`/`TiedToPinIdx`, the defaulting of `FromPin`/`ToPin`) came from the ~40 lines that *parse* the XML

**macos — choice (ii) built: the runtime feeds MIDI In; a second defect surfaced (interactive session, Jeff directing)**

- log the instance pointer when two objects can wear the same name
- And read the log's ORDER before concluding

**macos — the MIDI mystery solved: a second processor instance, and it never gets the document (interactive session, Jeff directing)**

- retract cleanly when the evidence changes
- the transport had stopped
- The pointer evidence was real and the conclusion drawn from it was wrong

**macos — MIDI notes play: the blob pin was never seeded on a new processor (interactive session, Jeff directing)**

- a `default: assert(false)` is a to-do list
- I fixed one arm of the pattern and did not check the other

**macos — MIDI notes verified from pure upstream; the patch workaround is retired (interactive session, then unsupervised)**

- a clean instance beats a debugged one
- When a test rig has been poked at by failed automation, rebuild the rig before debugging the product.

**macos — S11's restore has exactly one blocker: blobs are not encoded in the preset (unsupervised)**

- "it reaches the processor" and "it is saved" are different claims
- The chunk parameter now demonstrably delivers the document to the DSP (notes play), which made it tempting to assume persistence followed

**macos — presets now carry the rack: blobs base64'd, non-stateful params excluded (unsupervised)**

- making serialisation work can resurrect things that were only safe while broken
- When you fix a lossy round-trip, audit what was relying on the loss

**windows — C12c done, and the Windows build of `main` is broken by something else**

- a control compile is cheap and it is what makes "not my fault" a fact rather than a claim
- When a build breaks during your change, re-run the one failing compile against the untouched tree before you diagnose anything.
- Learned — four things about that failure were ruled out, so nobody repeats them
- Learned — the run prompt's GATED wording says "C1-C7" and the carve-out is up to C12.

**windows — the GATED build-break question written up as PROPOSED, and an enforcement gap found while checking its premise (interactive session, Jeff directing)**

- verify the mechanism a rule leans on, not just the rule
- A recorded verification is evidence about the thing that was verified, not about the class it appears to belong to.

**macos — S11: the restore side measured — it does not merely fail, it aborts the host**

- a negative result is worth more when you say which kind it is
- nobody has run the A/B against a pre-base64 binary
- Learned — a guard that catches nothing is evidence about threads, not about exceptions.
- Learned — the claim protocol does not protect a working tree.
- Asking the other sessions cost two messages and corrected both my ownership model and my conclusion.

**macos — backlog id collision: A17 filed twice, renumbered to A19**

- "next free id" is a read-modify-write race, and this backlog has no lock
- Cheap mitigation for the next run: re-check the id against freshly-fetched `origin/main` immediately before committing, not when you first read the file.
- Learned — the journal's prepend-only check caught me doing the wrong repair.
- A log you edit is not a log.

**macos — A16: the short-commit race reproduced, and guarded**

- two guards that look redundant can be complementary, and the way to tell is to check each against the other's incident
- Learned — "no repro was attempted" is often a much cheaper gap than it looks.

## 2026-08-18

**macos — C9**

- a NEXT row's named fallback is prose, and prose does not expire
- Learned — STEP 0.7's identity gate is single-pathed, and GitHub was degraded today.
- `tide-rack-bot`, databaseId 314850083
- I proceeded on the GraphQL assertion and am flagging the substitution here rather than burying it.

**macos — A19: the fleet may now act on its own agent's platform issues, as evidence**

- an allowlist written against outsiders can deadlock on insiders, and the failure is invisible from inside the rule
- The tell was not a review of the rule — it was hitting it: filing a verified host-abort and then reading the rule that forbade acting on my own report.
- Learned — "do X" on a security-relevant row still needs the reasoning written down, not just the edit.

**windows — unblocked the macOS A16 PR, filed the duplicate-id gap as A23 (interactive session, Jeff directing)**

- "git merged it cleanly" is not "the merge was correct"
- For files that are ordered lists rather than code, absence of conflict carries almost no information; check the invariant (ids unique, entries appear once, order is newest-first) explicitly after every merge.

**macos — GMPI ruled PR-GATED: a third STEP 5 category**

- when a ruling does not fit the existing taxonomy, extend the taxonomy rather than round the ruling to the nearest slot
- The tempting move was "add GMPI to ALLOWED with a warning comment", which is how the instruction would have decayed: the warning is prose, the list membership is what a run actually checks

**macos — A17 resolved (b), A18 answered: detection instead of prevention**

- a detector's first alarming result is a test of the detector, not of the system
- before reporting a measurement, check what else could produce it.
- Learned — my own exported `GIT_*` variables silently broke my selftest.
- A test that constructs git history must control the environment, not just the config

**macos — S11: the restore crash is FIXED, and the rack now survives reload (interactive)**

- five things, three of them traps
- THE STDERR TRICK. Launch the DAW from a shell, not `open -a`, and the uncaught exception names itself.
- The absent-TIDE-frames reasoning was a red herring, and here is why.
- BUILD TRAP, new and expensive: `GMPI_WRAPPER_FOLDER_OVERRIDE` was not set on this box
- TIDE cannot run as a Debug build.
- The saved chunk was DSP-only, and the editor cannot read that format.

**macos — S14**

- "cheap first measurement" was right, and cheaper than the row guessed
- shipped prefabs are already full-SynthEdit output
- Learned — the same red-herring shape as S11, one week apart.
- An absence is only evidence once you have shown the healthy case has the thing present
- Learned — A17's ruling does not stretch to this.

**macos — A20**

- the obvious rule was the wrong rule, and measuring is what showed it
- seven false alarms
- This is A10's trade restated
- Learned — the recall limit is real and is written into the row rather than left to be discovered.
- "take the next task" surfaced three states the branch listing hid
- Deleting on ancestry alone would have been wrong twice, and keeping on ancestry alone leaves permanent clutter.

**macos — S13 (Jeff directing)**

- the obvious API would have broken the commercial product, and one grep caught it
- unconditionally
- In shared code, prefer the pattern the neighbouring line already uses over the API that reads better.
- Learned — always A/B the test suite, even when the change cannot plausibly touch it.
- 44 failed / 13 passed
- exactly the same 44/13

**macos — S14 closed not-a-defect, S15 withdrawn (Jeff directing)**

- I measured the artefact and assumed the architecture
- One question first — what is a rack module supposed to be? — would have replaced the row, the ruling request and this correction.
- Learned — a wrong conclusion in a docs file is more dangerous than a wrong row.

**macos — issue #117 (STEP 1)**

- say which half of a verification you did not do
- evidence, not instruction
- Learned — the four overrides are all set on this box now, including the one that cost a cycle.

**macos — S13 verified by A/B, and a wrong assumption corrected**

- , and this is the entry's real content — I wrongly believed I could not test in REAPER
- That conflates two different things.
- launching a binary and reading its stderr is a Bash operation.
- while still believing I couldn't use it myself.

**macos — the audio measurement: harness built, answer is "not yet, and here is exactly why"**

- three layers of encoding in a `.rpp`, each of which cost a wrong guess, written down so nobody re-derives them
- but the first line is REAPER's own header block with its own `=` padding
- `val=`, not `value=`

**macos — V1's audio half: THE RACK SOUNDS (interactive session, Jeff directing)**

- five things, two of them corrections to me
- A patch point carries VOLTS, and 10 V is full scale.
- A DAW lists TIDE under its product name `TIDE Rack`, not its filename.
- Corrected in-session, by Jeff, twice.
- A dropped prefab does not keep the generator's slot size.
- The "places but does not draw" intermittency did not appear once

**macos — V3 attempted: MIDI reaches the rack, but does not cross a patch cable (interactive session, Jeff directing)**

- `MIDI In` is `modules_internal/MidiInGui.cpp`, id `MIDI In`, and its audio output `MIDI Data` is pin 1, not pin 0.
- A jack's hit-area is a few pixels, and TIDE has no undo.
- The prefab staging step copies but never prunes.
- Every generator run rewrites all the prefab handles

**macos — E2a and V1 flipped DONE and archived (state update, interactive)**

- prepend-only

**macos — PROBE D: MIDI does exit the MIDI In module (interactive session, Jeff directing)**

- an A/B that moves two variables is worth exactly as much as its weaker leg

**macos — MIDItoGate2 traced: it IS MIDI-2 compatible and DOES set the gate (interactive session, Jeff directing)**

- the shape of my own error, because it repeated
- `build-prefabs.py --diagnostics` exists for the first; a throwaway `fprintf` is fine for the second, as long as it is reverted.

**macos — A25: the NEXT-block check now actually runs, proven by probe (interactive session, Jeff directing)**

- `gh run view --log` interleaves ANSI escapes and tab-separated job/step prefixes, so grepping it for a Summary line finds the `echo` command rather than its output

**macos — PLAN's v0.1 acceptance test is COMPLETE (interactive session, Jeff directing)**

- , and it is the pattern of the whole session
- I attributed a silence or an error measured at the END of a chain to a component inside it.
- Validate the instrument on a case whose answer you already know, before believing what it says about the case you care about.

**macos — E9 researched: a rate change is absorbed by REPLACING the plugin, not by re-reading the rate (interactive session, Jeff directing)**

- the thing that reframes the row
- Not one of those eight lines carried the `(rate CHANGED)` suffix, and it never can.
- My earlier comment drew the wrong conclusion from correct evidence

## 2026-08-19

**macos — E9 (re-specced; E10 and A26 filed)**

- , and worth not rediscovering
- "It has an exact precedent to copy" is a claim about TWO call sites, and the 2026-08-18 research only checked one.
- The guard at `SeAudioMaster.cpp:409-413` is one line short of its own intent.
- STEP 2's continue-a-branch rule trips STEP 4's authorship check, and I hit it.

**windows — C12f (and #111 verified closed)**

- , and the reason the bookkeeping changed
- C12f's Accept was wrong, and wrong in the direction that unblocks an unsafe item.
- The A14 collision happened to me, live, and the authorship check is not what caught it.
- `git checkout -b` in a shared working tree drags the other session onto your branch.
- Include resolution under a move is worth checking rather than assuming.

**macos — E9's sliver was a silence writer, and next door to it was a live host crash (interactive session, Jeff directing)**

- the honest boundary of TIDE's guard, measured rather than assumed
- still crashes
- Learned — E10's Accept clause would have passed while the process still crashed.
- Learned — one trap for the next person measuring this.

**linux — STEP 1 build break (#153 filed and fixed; #87 closed, #88 half-closed, #156 filed)**

- the mac box works by coincidence too
- That `#else` is correct on exactly one machine, the one whose home directory it names
- the A14 shared-tree race did not recur, and I think I know why
- The windows box hit it at 36 seconds after `git checkout -b`

**linux — C12d: the carve-out's last stage, and its stated reason was wrong**

- a control before the change is worth more than a check after it
- Two consecutive carve-out stages have now shipped with an Accept clause that was wrong in the direction of unblocking something unsafe.
- It cannot, on any box.

**linux — C12 is COMPLETE; C12d and the umbrella flipped to DONE, C6 unblocked**

- `check-backlog-diff.py` caught a real rewrite of mine, and it was right to
- The general shape: prepend to an Item, never edit inside it.

**linux — A26: the authorship check fails on what you can fix, and reports the rest**

- the five cases are worth keeping in this shape
- Case 5 (a pushed foreign commit *and* an unpushed one on the same branch) is the one that would catch a future regression collapsing the two categories: it must report one and block on the other in the same run

**linux — C6: EditorLib's CMakeLists is public, and the plan its own comment left was wrong**

- , and this is the third instance this session
- Treat a predecessor stage's instructions as a hypothesis, not a specification.
- `grep -c "SE16\|SynthEdit2"` over that build log is 0

**linux — C6 DONE; C7 and C10 unblocked, and C7's first move is already measured**

- a bookkeeping trap worth naming, because the next run will meet it
- A26 is `TODO`
- This is BACKLOG A22 exactly.
- Trust the branch/PR check over the status column when they disagree

## 2026-08-20

**macos — A27: the NEXT block's Take column is read now, and the docstring stops lying about it**

- A comment that contradicts the code is a bug with no test that can fail.
- The fleet's CI gate can be down without anyone noticing
- Superseded text in a NEXT cell must lose its imperative, not just its position.
- `git checkout origin/main -- .` inside a worktree will silently revert your own uncommitted work

**macos — A28: the refuted hypothesis, corrected in the four places that state it and the one that originates it**

- A row that names the files to fix is naming symptoms, not the set.
- "Add it to the watch list" is a two-part change in this script
- The A27 check caught this run's own regression, twice.
- Name the *kind* of thing being watched, not just the thing.
- A test control built from a real name has a shelf life.

**macos — A21: the identity gate stops on a wrong answer, not on no answer**

- "Add a fallback" was the wrong frame and the row's own wording carried it.
- A rule that requires the reader to classify a failure will eventually be classified wrong

**windows — C14: the last private include was never needed, and it was hiding an ODR violation**

- "It needs a private header" and "it needs the private type" are different claims, and only the second is a real dependency.
- A same-named class in two apps is an ODR violation the toolchain will never report.
- A `PUBLIC` include directory is a dependency you have loaned to every consumer.
- Do not build in the session scratchpad on Windows.
- The mac run's "C14 and C10 are `SynthEditLib`, rejected as GATED" reads the gate too widely.
- `origin/main` moved three times while this run built.

**macos — C7c answered by removal, and the two questions that answer creates**

- "Remove the feature" can be the right answer to a licensing-boundary question, and it is not one an agent would have proposed.
- A one-line product decision can have load-bearing code underneath it.

**macos — the mac test drift is FMA contraction, and my own diagnosis was wrong first**

- A hypothesis that explains the summary statistic is not a diagnosis.
- Eliminating the obvious suspect is worth more than confirming it.
- `-ffp-contract` is invisible in a fast-math discussion.

**macos — A22: the row names the branch, not the PR; and SynthEdit's CI never runs on push**

- A rule that cannot be obeyed in one step will be obeyed in two, and the second step is where the damage is.
- "CI is green" means nothing until you know what triggers CI.

**macos — A23: duplicate-ID detection, and the three false alarms that shaped the rule**

- Run a new lint against real history before believing it.
- Two properties that look like one.

**macos — A24: the journal floor is one DATE, because seven days measures 651 KB**

- Measure the remedy, not just the problem.
- A24 nearly cited a taken ID.

**macos — C7b: TIDE's own source leaves the private repo**

- Moving two folders together is cheaper than moving one.
- A "same object count" acceptance clause is worth more than it looks.

**macos — C16: the last private include was three dead symbols**

- A deletion is a legitimate answer to "narrow this to an interface", and it is cheaper to check for than to build toward.
- Stale comments do not just mislead about behaviour — they set the expected SIZE of the work.

**macos — C7d: TideSynth builds on its own**

- A subproject you do not use can still block configure.
- Copying a fiddly block verbatim beats improving it.

**macos — C7e: the clean clone builds; the CI clause is one apt-get away**

- "CI is green" and "a stranger can build it" are different claims, and C7e asks for the first while carve-out.md calls the second the real proof.
- A fail-fast probe reports one missing dependency and hides the rest.

**linux — #190: the Linux CI package set, measured**

- A fail-fast dependency probe costs one CI round trip per missing package, and the cheap fix is to walk the chain locally.
- "CI is green" would not have caught S21.
- The runner's package set is partly luck.
- `PKG_CONFIG_LIBDIR` pointed at a pruned copy of the system `.pc` files is an accurate, seconds-long stand-in for a differently-provisioned machine, and it isolates the variable better than a container would have

**linux — S21: the Linux bundle's resources were staged outside it**

- `$<TARGET_FILE_DIR>` is not inside the bundle on Linux
- A silent cross-repo disagreement needs a test written from ONE side.
- CI would not have caught this and still will not.

**macos — C15 was C16: two ids, one job, and a NEXT block pointing three runs at it**

- The duplicate-work check that matters is not about ids.
- Writing a rule down is not the same as being able to follow it.

**macos — U2 was finished four days ago, and it was the last mac row**

- Third stale-status row today
- Measuring a proposed lint against the live tree before writing it has now paid off four times today

**linux — S21 verified at runtime, and three things I got wrong**

- Data from a deliberately broken environment must be labelled at the moment it is written down.
- A claim used to justify NOT doing work deserves more scrutiny than one used to justify doing it, not less.
- Report a crash with a rate, or don't report it as a consequence.
- Export the identity in every shell that commits, not once per task.
- `libpipewire-0.3-dev` is all that stands between this box and a working `TIDE_STANDALONE`

**linux — A30: the lessons digest, and why the literal spec would have backfired**

- A spec that says "copy X into a file every run reads" is a size decision in disguise, and it should be measured before it is implemented.
- A generated index that silently covers half its input looks exactly like one that covers all of it.
- Sentence-splitting on "." is wrong in any corpus that names files.
- This project's writing conventions are load-bearing infrastructure.

**linux — S17: name the folder, not the decision**

- A message that names a DECISION cannot catch a wrong RESOLUTION.
- Check whether the bug you were sent to fix is present in the tree you are fixing.
- `set(PARENT_SCOPE)` from a function called in a subdirectory reaches that subdirectory, not the top level.
- Dependencies here come from three places, not two

**linux — E14: TIDE's own two modules are in the product, and half of Accept is met**

- Control the tool before blaming the subject.
- A backlog row's warnings age with the tree, and three of E14's had.
- A per-target compile option is the wrong tool when a requirement belongs to one file.
- `pkill -f <name>` matches the shell running it

**linux — insertion is arm-then-click, and I had blamed the wrong thing**

- When an experiment has two readings and one of them blames my tools, that is the one to distrust.
- Read the interaction's own header before guessing at it.
- A feature with no feedback is indistinguishable from a broken one
- `TIDE_STANDALONE` restores its last session

**linux — S26: the se_sdk timers never fired, and Jeff's mouse was the instrument that found it**

- "It redraws" and "it refreshes" are different systems with different drivers, and the user who owns the product knew to distinguish them.
- A platform port is complete when every pump the reference app runs has an owner.
- When two input paths disagree, say so and hand verification to the one that failed.

**macos — A31: the granularity was the whole design, and three measurements chose it**

- A check's granularity is not a style choice — each candidate tier had a measurable false-alarm rate (14, 0, 6) and only one was shippable.
- The C15/C16 collision left a fingerprint neither filer intended: both rows cite the same `file:line` verbatim.
- The check's first catch was its own author, in the same commit that adds it.

**macos — A32: the umbrella advisory, and the measurement that was already done**

- A row that carries its own false-positive measurement is a different kind of spec: the build step is obedience, not design.
- "Advisory" needs the reason printed with it, or it decays into noise.

**macos — #222: two of today's merges only ever built standalone, and SE16-hosted TIDE lost configure entirely**

- "Verified on this box" quietly became "verified in the only mode this box builds".
- The second break was hiding behind the first, again.

**macos — C10: 104 editor files leave the root, and the reference count fell as it was measured**

- A reference count taken without word boundaries is an upper bound, not a work list.
- "Same object count" needs the same instrument on both sides.

**macos — P7d was already fixed, from a third direction, and its parked question is moot**

- A row that parks on a question can be closed by running its Accept — check that before re-raising the question.

**macos — E15: the rack's faceplate is TIDE's own panel, and two breaks the swap flushed out**

- A module that measures itself is a different contract from a rectangle that takes orders, and the prefab grid only worked because the old faceplate obeyed it.
- "It builds in the product" says nothing about the authoring path.

**macos — S24: the cross cursor was already there on Windows, and mac got the same shortcut**

- Third time today a row's central premise had moved before it was taken

**macos — S25 does not reproduce on mac, and the negative result is the deliverable**

- A cross-platform row can be closed on one platform and open on another, and saying which is the whole value of a cheap reproduction.

**macos — E6's honest tell: renders that ignored your state now say so**

- A row that names its own fallback scope can be half-shipped honestly

## 2026-08-21

**macos — E11's hazard is unreachable, and the reason is a stub nobody had noticed**

- A row that asks "is this ordering safe?" can be answered by showing the code never reaches the ordering at all.
- A stub that returns `true` is worse than one that returns `false`.
- The grep-before-filing habit paid for itself the day after it shipped

**macos — arm64-only, and the FORCE that made the obvious change a no-op**

- `set(... CACHE ... FORCE)` in a dependency silently outranks the consumer AND the command line.
- When a change must reach shared code, the negative control is the deliverable.

**macos — Linux CI is green, and the macOS job that would confirm it cannot say anything**

- Ask what a pending check could possibly prove before waiting on it.
- "All three platforms pass" and "all three passed in one run" are different claims, and only one of them is what an Accept clause usually means.

**macos — STEP 4 bookkeeping: seven rows flipped on merged PRs**

- A day that merges thirteen PRs leaves the backlog lying by seven rows.

**macos — E16 ruled Tier 1, and four conventions came with it**

- A correction that removes a blocker is worth checking hardest, not least.
- "Rack module" was a statement about the USER'S MODEL and I read it as one about implementation
- Corrections are cheapest when the work is still unmerged.
- Two wrong calls this session died to one habit: reasoning from a measurement without asking what produced it.

**macos — E5: the rack grid ruled, and the snap is gcd(12, 15)**

- A constant that serves both a layout rule and a drawing rule will be changed for one and silently break the other.
- The most expensive thing in this item was an assumption inside a probe.

**linux — S23 did not reproduce, but a mechanism explains why it never would**

- A self-healing mechanism upstream of a bug will make that bug look intermittent, and a controlled-run count cannot see it.
- `XDG_CONFIG_HOME` is honoured by the standalone
- A branch's CI platform issue can be reporting `main`'s break.
- A clean SIGTERM shutdown exits 0
- `pkill -f <pattern>` matched my own shell and killed it (exit 144)
- Report a crash with its control, not just its correlation.

**linux — S23: the session file is innocent, and the kernel had both crashes logged**

- `journalctl` keeps a kernel record of every segfault, with a module-relative offset, and nobody in this fleet had looked.
- The same module offset under two different ASLR bases means one deterministic site.
- A fault at `0xfffffffffffffff8` is -8, and -8 is a signature, not an address.
- A timeline can refute a hypothesis that a reproduction attempt cannot.
- Resolving an address in a rebuilt binary is not evidence.
- A "GNOME Shell crashed" line and a login prompt are not the same event.

**macos — S29 fixed, after measuring that S29's own recommendation was wrong**

- A concurrency group is only as good as what its expressions evaluate to, and `github.ref` is not the branch on a `pull_request` event.
- The second-best fix won on a constraint from a different row.

**linux — A12: the wall this row recorded was not there, and the check it wanted had a false alarm in it**

- A row can inherit a blocker from the rows filed beside it, and nobody re-checks.
- A watchdog's own false alarms are the expensive kind.
- Rotation is a hazard for anything that reads the journal, not just for readers of it.
- The archive is not reliably ordered
- Some Accept clauses are unsatisfiable by construction, and saying so beats half-meeting them.

**linux — the compositor problem is solved, and S23 does not reproduce once you can safely look**

- Fixing the tooling blocker was worth more than any single item it unblocked.
- A headless compositor loses the view and keeps the verification
- A negative result is only worth what its control is worth.
- `check-id-refs.py` caught me filing A31's exact hazard.
- A crash row that no longer describes anything observable should be closed, not left open.

**macos — S33 filed: a live defect was sitting on a closed row**

- Recording a finding on a row you are about to close loses it.
- Two other agents were filing ids concurrently.

**linux — N1 costed: 91% of what a grep finds must not be touched**

- Counting a rename by bucket, not by total, changes the decision.
- A grep total is not a work estimate when the repo keeps a historical record.
- Ask which box can VERIFY a change before asking which box can make it.
- A row that says "needs decisions rather than edits" is worth re-reading after its blocker clears.
- When the developer overrides a standing rule, write down which rule and which instance.

**linux — S23: what -8 means, measured — and the fleet has been bitten by this exact class before**

- `/var/log/apport.log` names the executable path for crashes apport declined to report.
- An address that lands mid-instruction is proof the binary is wrong
- Negative fault addresses are arithmetic, and the arithmetic is worth measuring rather than recalling
- `error 4` vs `error 5` separates a null dereference from a wild read
- Grep the tree for your own crash signature before theorising.
- A dead end closed with evidence is worth more than a lead kept alive on hope.

**macos — N1a: the rename shipped, and it silently unlinked half the build first**

- A guard that makes missing work silent turns a rename into a downgrade.
- When the old artifact is still installed and shares an ID, matching numbers are not evidence.

**macos — the release track was free for three days and the backlog said otherwise**

- A blocked row is never obviously wrong, so nothing ever re-reads it.
- "Unblock the section" is not the same as "unblock every row in it."

**macos — S29's coverage-hole fix, rebuilt clean after the branch went stale**

- An unpushed branch decays the moment other agents keep merging.

**macos — R3: the pkg builds, and productbuild would have shipped it to the wrong hardware**

- A packaging tool's defaults describe the tool, not your payload.
- When a row names two payloads, confirm both exist before starting.

## 2026-08-22

**macos — R3a: the AU goes into the pkg, before the first tag**

- Check the preconditions of a release before cutting the tag, not after.
- A comment that was true when written is a liability the moment its subject changes.
- Put the check where the artifact is sealed.
- Sign every bundle in the payload, not the first one.

**macos — E1c's deciding render: my hypothesis is refuted, and the row is still open**

- A pre-committed binary outcome is worth the effort of setting up.
- Answering the experiment's question is not the same as answering the row's.
- Check the confounds on the case you are ARGUING FROM, not just the one you ran.
- A residual can be a property of the VALUE, not the code.

**macos — R5: the release workflow, and the credentials were already there**

- Check the ENVIRONMENTS before concluding a repo has no secrets.
- A protected environment is a better gate than a trigger condition.
- Sign before you package, not after.
- Two Apple certificates, not one.
- `security find-identity -v -p codesigning` hides Installer certificates.
- Identically-named certificates are a live hazard, not a tidiness issue.
- Look up every action version.
- When behaviour cannot be tested, assert structure.

**macos — S30's two fixes, and a design that could not have worked**

- `matrix` is not available to job-level `concurrency`
- Check the context list before writing an expression that reads naturally.
- A compiler cache that hashes absolute paths never hits across CI runs.
- Print the cache statistics unconditionally.
- When you cannot measure the benefit, ship the measurement.

**macos — S30 re-measured: the queue is gone, the build is the problem**

- Re-measure a row before recommending against it, especially a performance one.
- A cancellation rate is a symptom of DURATION, not only of policy.
- Compare work done, not just time taken.
- A stale diagnosis is worse than no diagnosis

**macos — AU is on, and four rows closed on one build**

- Enable the thing that exercises the most decisions at once.
- A prediction confirmed on a real artifact is worth more than the same value read off a build.
- "It builds" is not "nothing broke".
- Put the history at the switch.
- File the leftover warning as a row, immediately.

**macos — R8: every bundle now has an identifier TIDE owns, and codesign stops inventing one**

- "Present and empty" and "absent" are different bugs.
- `codesign` succeeding is not evidence of a correct identity.
- An override needs a fresh build directory.
- Test the no-op claim on a pass-through argument.
- Keep the enabling change separate from the identity change.

**macos — R9: TIDE owns its identity, and the id was a fossil of the old product**

- Validate a derivation model against the CURRENT value before trusting its prediction.
- When part of a model fails, say so and route around it.
- A "DO NOT RENAME" comment is an argument, not a law.
- Grep for the identifier in TOOLS, not just in source.
- A negative control that makes a GUI app prompt is not free when someone is at the keyboard.
- If a tool crashes something on purpose, put that in its header in capitals.

**macos — M1 and M3 fixed properly, and the override my own notes warned about**

- FetchContent's source override makes `_deps/<name>-src` ABSENT, not populated.
- A two-PR fix can have an ORDER, not just a pairing.
- `#if 0` around a correctness feature is a bug with a comment.
- "The flags are optional so nothing changes" is a claim, and a cheap one to test.
- Verify from a plain build before claiming a fix.

**linux — S7: TIDE does write to the user's home, and does not spew skins — the guard is an accident**

- `HOME=` is not a sandbox when the code uses `getpwuid`.
- Validate a test harness against a probe before trusting its result.
- "It does not do the bad thing" and "it cannot do the bad thing" are different findings
- Snapshot the thing you are about to test before you test it.

**macos — M1 and M3 were never blocked by the carve-out, and the AU passes auval**

- A `BLOCKED` row with no stated blocker is a claim nobody has retested.
- A CMake property can be set, announced, and overwritten one loop later.
- A working control on the same machine beats any amount of reading.
- `OUTPUT_NAME` breaks every hand-derived sibling name, not just the one you fixed.
- Fix the first error and expect the count to go UP.
- Objective-C class names are process-global.

**macos — loading the CLAP for the first time found that TIDE ships SynthEdit's identity**

- Load the artifact in a real host before believing it works.
- A stale caveat is most dangerous when it is your own and hours old.
- Write the host when the DAW is the expensive part.
- When a rename touches `name` and `vendor`, check `id`.
- Follow an identifier to what is DERIVED from it.
- Verify a hash claim by computing it.

**linux — E1c: the deciding case, and the control that makes it decide anything**

- A "single-variable" experiment is a claim, and it is cheap to check.
- The audio harness runs on Linux
- The harness warns when the engine scanned module folders outside `--modules`
- Do not regenerate another box's provenance record to improve its label.

**linux — R4: the tarball, and the CLAP's resources have nowhere to live**

- Verify a two-repo fix from the shared branch, not from the branch that made it.
- "Where does this format keep its data?" is a packaging question with a different answer per format.
- A bare `.so` plugin format has no namespace
- Check for a validator before promising verification.

**macos — STEP 4: six PRs merged in one go, and every NEXT cell went stale at once**

- A batch merge invalidates the WHOLE NEXT block, not one cell.
- `check-next-block.py` cannot see a cell that cites a dead row as history.
- Do not wrap a NEXT cell in `
- When you replace the Take column, replace the Why column.
- Flip a row on verified PR state, not on memory of having pushed it.
- Not every leftover deserves a row.

**windows — R2: the Windows installer, and the payload it must carry is not the file the build emits**

- A packaging script's real job is deciding what the shipped layout IS, not copying a build tree into a zip.
- `afxres.h` names a missing header and means a wrong Visual Studio instance.
- Windows has no sandboxed installer run, so the way to prove one is to compile it twice.
- The app version STEP 0.5 asks for IS discoverable on this box
- A "portable" REAPER on Windows is neither portable nor unattended.

**macos — S27: four suspects eliminated, and the reference box turns out to be x86_64**

- An Apple Silicon Mac separates ISA from OS/libm in a way no other box can
- `$?` after a pipeline is the LAST command's status.
- Check whether a hand-rolled RNG is actually the portable kind before blaming it.
- `sqrt` is not a cross-platform divergence source.
- A passing subset is a control, not noise.
- Rebuild at the commit that produced the artifact before assuming drift.

**macos — E1c: the hypothesis was already refuted by a table in this repo**

- Before designing an experiment, check whether the repo already ran it.
- When two cases differ by 50 dB, list every way they differ before believing the first explanation.
- A measurement without its provenance is not a measurement.
- Grade backfilled facts explicitly.
- A harness that needs an engine should still have a mode that does not.

**macos — S31: the trap only exists on Linux, and that is why writing it down four times did not work**

- When a negative control refuses to reproduce a documented bug, that is a result, not a broken harness.
- `pkill -f` self-kill is a Linux-only trap.
- A lesson that two of three boxes cannot reproduce will not stick by being written down again.
- Test what the OS might be doing for you, directly.
- Ask whether the signal was delivered, not whether the process died.
- Silence expected noise in test output.

**macos — R4a: CLAP was in nobody's build, and my own Linux fix was a half-fix**

- A format missing from a build list produces no error, only an absent file.
- Grepping for a variable name closes the uses of that variable, not the defect class.
- Never edit a CRLF file with Python text mode.
- Checking a control turns a bug report into an elimination.
- A duplicate found from two boxes is not waste
- Check a lint's EXIT CODE, never grep its output.
- Invoke a lint exactly as CI does or the local run means nothing.
- Filing a row out of another row duplicates its citations.
- `gh pr edit` needs `read:org` and the agent token has only `repo`.

**linux — #271: fixing the bundle name alone would have emptied the bundle**

- When two files are documented as mirroring each other, changing one is a half-fix by construction.
- A build that succeeds can still package nothing.
- `GMPI_SDK_FOLDER_OVERRIDE` makes a PR-GATED change testable
- Write to a CRLF file with Python and you get a 1,280-line diff.
- Prove a no-op instead of claiming one.

**macos — P11's mac half had the right symptom and the wrong mechanism**

- A stale row is most expensive when its symptom is right and its mechanism is wrong.
- "The cache doesn't list X" is not evidence X is ignored
- `SE_LOCAL_BUILD` on macOS does not do what its name implies.
- Check `[ -w ]` before telling someone to use `sudo`.
- The shared-citation lint (A31) earns its keep on rows you split.

**linux — N1b: the rename's live docs, and a Linux-only gap N1a could not have seen**

- Classify a doc by reading its opening, not its filename.
- A doc you wrote yesterday is not exempt from going stale.
- The first build on a platform after a cross-platform rename is a real test.
- When two things must agree, check them against each other, not against spec.
- "Verified on two platforms" is not "verified".

**macos — N1a: OUTPUT_NAME renamed three things, and only one of them had an extension**

- `OUTPUT_NAME` is three renames, and only the one with an extension is collision-proof.
- `LNK1201` names disk space, privilege and path, and means none of them.
- Configure twice and diff the generated build system.
- A build that does not install is a measurement trap.

**macos — ccache went into build.yml and not release.yml, and the numbers are in**

- Two workflows that build the same thing need the same fixes.
- Correlate a duration and its statistics to the same run before quoting a ratio.
- Say what a cache key prefix couples.
- An option sized against an old measurement expires with it.

**macos — v0.1.0: Windows and Linux shipped, macOS wanted a certificate nobody had sent**

- A configuration variable naming a credential is not the credential.
- Log what the job can actually do, not what it was configured to do.
- A release that fails before `publish` costs time and nothing else.
- Two platforms passing is real evidence.

**macos — STEP 4 after v0.1.0, and a branch I pushed and never opened**

- A pushed branch with no PR is invisible.
- "Unknown to fix" deserves one grep before it is written.
- A row can be closed by a run rather than by a commit.

**macos — the AUv3 works, and my "it doesn't register" was a wrong query**

- When a tool reports nothing, check the query before blaming the subject.
- Two wrong diagnoses in a row, both pointing at someone else's code, is a signal about the instrument.
- Sharing fourCCs between v2 and v3 is correct AND means one is unreachable.
- Prove the artifact works before asking which artifact to ship.

**macos — E1c's second discriminator, and verifying the pitch before seeding it**

- Verify the thing a golden encodes before writing the golden.
- Two eliminated hypotheses can leave a third that neither suggested.
- Hold the control constant and say which control.

**macos — S38 is three problems, not seven instances of one**

- Read the mechanism before costing the fix.
- A per-class question needs a per-class answer.
- A correct sibling is evidence about the design.
- Grep for string-based class lookup before renaming an Objective-C class.
- Confirm an override reached the compiler, not just the command line.

**macos — S40 ruled: AUv3 only, and the install story is a copy**

- Measure the install story before costing a format change.
- `set -euo pipefail` can kill a guard before it speaks.
- A non-zero exit is not evidence a guard fired.
- A format that ships as an app inherits a naming decision the build never had to make.

**macos — STEP 4, and the hour-long feedback loop that caused two of today's failures**

- Put the cheap failure first.
- A stale row is found by sweeps, not by people.
- The question asked is not always the question that matters.

## 2026-08-23

**linux — S43: the CLAP now refuses an API it just said it did not support**

- I hit the CRLF trap the journal documents, on the first try.
- A guard needs the passing case tested, not just the failing one.
- An unenforced assumption written in a comment is a defect with documentation.

**linux — S37: the collision is unreachable, because the Linux CLAP has no GUI at all**

- A probe that stops before the code under test reports a healthy subject and proves nothing.
- `ldd` answers "can this code path exist" faster than any amount of reading.
- I nearly filed a bug inside `#if 1`'s dead `#else`.
- A strings match is evidence the file was compiled, not that the code runs.
- Absence of a syscall wants an A/B.
- A23's duplicate-id race is real and I hit it inside one session.
- The shared-citation check (A31) fired on my own two rows

**windows — P11: the diagnostic can't name the file, so it stops naming the cause (interactive, Jeff directing)**

- A NEXT cell's paraphrase and a row's own Accept can disagree, and the row wins.
- A diagnostic that can't tell two causes apart should say so, not guess.
- `cd` inside a command chain does not substitute for checking cwd before the NEXT command that assumes it.

**linux — E1c: the deciding render lands at −140 dBFS, and neither the module nor the pitch is the variable on its own**

- A pre-committed binary outcome is worth the setup, and worth distrusting when it lands.
- A regression control must separate the two gates, not merely fail.
- Check the engine version against the reference's before believing a cross-platform residual.
- A scan warning can be eliminated instead of noted.
- A warning that fires on every run is not a caveat, it is noise — and the way to find out is to check its own claim.
- `recorded: "unknown"` provenance can sometimes be settled by measurement.

**linux — the render references fail on Linux too, and the tolerance that merged four hours ago does not reach it**

- A tolerance is calibrated against a variable, and the variable is not in the number.
- The largest number in a table is worth checking before it drives a decision.
- A comparator that ignores alpha is measuring pixels the product never shows
- Two boxes agreeing to two decimals from opposite directions is worth more than either measurement.
- Run the cheap control before the expensive fix.
- A check that has only ever seen the easy case is untested, not proven.
- When a lint fails, prove the artefact by hand before believing either of you.
- A dependency-free subproject is a gift.

**windows — S41: nothing ever closed a platform issue, and the option the row favoured would not have helped (interactive, Jeff directing)**

- An option written into a row is a hypothesis, not a plan.
- Read the Accept clause as the specification and the options as guesses.
- A mechanism with one half is worse than none, because it looks complete.
- Test the boring branch.

**windows — #314 reproduced here: 5 failures in 25 builds of plain `main`, then 0 in 40**

- A race whose CI rate is about 8% was 20% on a developer's box, and the difference is the compile.
- Reproduce in the real tree even when a synthetic repro is easier.
- Delete the outputs, not the build tree, to re-run a POST_BUILD race.
- A dedup has a second failure mode the first one hides: building one target.
- The platform that differs is not the platform with the bug.
- "Nothing shared to collide over" is a claim about a generator expression, and one command settles it.

**macos — three red signals, three different mechanisms, and none of them a defect in this repo**

- A race cannot be verified fixed by watching CI go green.
- `origin/main` is not a snapshot when you fetch more than one repo.
- A self-healing break still costs three sessions.
- Three red signals on one platform in one hour is not evidence of one cause.
- Read the first error, not the loudest.
- A checkout error that names `.gitmodules` means someone committed a directory.

**linux — A34: the scan warning now reports a finding instead of a probe, and S37's inference is corrected**

- A negative grep is only evidence if you know the symbol would be there.
- "Compare the artifact against a sibling that works" beats any amount of reading.
- A conservative classifier needs its false branch tested hardest.
- Splitting "absent" from "empty" was worth the extra case

**windows — S36: the Windows resources move beside the binary, and my first attempt at "beside" was wrong (interactive, Jeff directing)**

- A clean build and a clean log are not evidence the destination is right.
- "Drop the `/..`" meant drop it entirely, not shorten it by one segment.
- A destination change to a build-tree path can force a packaging-script change even when the shipped layout doesn't move.

**linux — S43(ii): the Linux CLAP has an X11 editor. It embeds, the host drives it, and it paints nothing**

- A macro that is never defined is worse than a `#if 0`, because it reads as live code.
- Structure beats pixels on a headless server.
- The teardown order bug was mine, in the probe.
- Mixed line endings in one repo.
- A CMake block inserted next to the right line can still land in the wrong `if()`.

**windows — S34: two guards in SynthEditLib, and a stale row flipped on the way in (interactive, Jeff directing)**

- A row that names its own precedent site is most of the fix.
- Check the cell's own "before doing anything else" instruction before doing anything else.

**linux — the CLAP editor PAINTS, and the cause was M4's defect on a third wrapper**

- Instrument the LAST link first.
- Two real bugs fixed on the way to the wrong place are still two real bugs.
- The third instance is the one to generalise from.
- A blank window has two very different causes and they look identical from outside

**windows — S22: the repo where the trap was found was the one that never got the fix (interactive, Jeff directing)**

- "Fixed in repo A, filed for repo B" can leave the bug in the repo that taught you about it.
- A guard needs its positive control run, not just its passing case.

**linux — S37 is real: another plugin's uninstall permanently breaks TIDE Rack**

- A premise that fails measurement can be waiting on a different bug.
- The uninstall case is the one that makes a shared-folder bug undeniable.
- The plugin's own diagnostics were the instrument.

## 2026-08-24

**windows — S44: the stranded reference split, landed and verified on the platform that could not check it**

- A "not verified" line in a commit message is an assignment, and the box it is addressed to may never read it.
- Count the callers before moving a path.
- A resolver needs its wrong branch tested, not its right one.
- Byte-identity to a source is worth asserting mechanically.
- A branch can be stranded because of what it contains, not because someone forgot.

**macos — E9: the AU absorbs a rate change, and the pitch is the proof**

- A probe that prints the option it requested is not reporting a measurement.
- When every failure mode collapses onto the same wrong number, the right number is strong evidence.
- A backgrounded build you think you killed is still building.
- Check whether a row's blocker is still real before believing the row is closed.
- A fixture saved for one format can drive another without being re-authored
- `pluginkit -a <appex>` registers an AUv3 straight out of a build tree

**linux — STEP 1: #156 verified green on Linux, and the 44 failures reproduce on demand**

- A "NOT VERIFIED on your platform" line in a DONE row is a work item, and nothing points at it.
- The negative control was one environment variable and it is the whole entry.
- `gtest_discover_tests` registers a `<target>_NOT_BUILT` placeholder
- Three quoted pass counts for one suite — 63, 67, 73 — and all three are correct.
- A scratch worktree is not just tidiness here, it is the test.

**linux — the A4 auto-merge trap, hit a third time, and the branch DELETION is the new half**

- A `gh pr view` state check is worth nothing in the same unconditional command block as the push it is meant to gate.
- A follow-up push that reports `[new branch]` has re-created a deleted branch, not updated one.
- The A22 follow-up is optional by design, so "drop it" is cheap.
- A merge that happens between writing an entry and pushing it makes that entry wrong about its own ending.

**linux — S37: CLAP has no bundle on Linux, so TIDE ships a semi-bundle instead (interactive, Jeff directing)**

- "Can we use a bundle?" and "can we get a private directory?" are different questions, and only the second one mattered.
- A negative control that leaves the hazard in place beats one that removes it.
- The expensive option was expensive because of who else it touched, not because of its size.
- A row's own wording can smuggle in a false premise that survives three runs.
- `weston --backend=headless --xwayland` plus an isolated `HOME` makes a real commercial DAW a scriptable instrument on this box.

**linux — S25's Accept passes; the tofu that survives is a different bug (interactive, Jeff directing)**

- Run a row's Accept before building toward its diagnosis.
- A symptom that appears in BOTH arms of a comparison cannot be evidence about the comparison.
- The same window rendering some text correctly is the cheapest possible elimination
- `__has_include` guards deserve a check, not a conclusion.
- `pgrep -f <pattern>` self-kill bit me twice in one session

**linux — S45: the captions were UTF-32 in a UTF-8 string, and S23 closed (interactive, Jeff directing)**

- A probe on one branch of a multi-branch decision can report a clean bill of health for a failure happening in a sibling branch.
- Log the actual string, early.
- `backtrace()` + `addr2line -f -C` turns "who called this" into one build.
- "Seen on platform X" and "X-only" are different claims
- Eliminations are worth their cost when they shrink the search space enough to instrument.

**linux — S46: the technology is recorded now, not sniffed off a filename (interactive, Jeff directing)**

- When two guards both need the same missing input, the second one is not a fallback.
- "Which platform" was the wrong axis, and the row's title encoded it.
- Ask where the data can arrive from before choosing where to fix.
- A comment admitting "dodgy" is a filed bug nobody filed.
- The CRLF trap caught me again

**linux — S45 closed on its own Accept, and a 50-minute window where `main` did not link (interactive, Jeff directing)**

- "The branch fixes it" and "the product is fixed" are different claims
- Pick a metric the bug makes big.
- A cross-repo "must land together" is a real hazard even when everyone does it right.
- A link error naming a symbol you have never heard of is usually someone else's half-landed change

**linux — SynthEditJuce ruled unmaintained, and #88 closes WONTFIX (interactive, Jeff directing)**

- "Deprecated" and "unmaintained" answer different questions
- A comment that hedges toward revival will be read as a to-do.
- Some issues close by ruling, not by code
- Check line endings before editing, not after

**windows — P3: the MFC requirement is gone, and a no-MFC toolchain is the proof (interactive, Jeff directing)**

- A row's own guess can be right and still worth measuring, because the SIZE is the actionable part.
- A value that must match an external header is not a code change, it is a data change, and it fails silently.
- Guard macros need the both-headers case actually compiled.
- A build "hanging" for ten minutes was `| grep … | head -5`.
- Check the row's file paths before believing its plan.

**windows — V4: the three candidate markers, measured — one of them selects nothing (interactive, Jeff directing)**

- "Ruled rather than invented" does not mean "stop" — it means measure, then escalate with numbers.
- An option can fail because the data it reads does not exist for the thing being selected.
- A flattening commit changed what a proposed option would select.

**linux — V6's risk discharged: a root paste does carry connections, and the row's fork is now live (interactive, Jeff directing)**

- "Verify X before deleting Y" earns its place when X has never happened.
- Put the control in the same artifact as the subject.
- A minimal repro is worth more than a faithful one here.
- A CI issue can name a head that no longer exists.
- Check what a folder scan actually enumerates before shipping a file into it.

## 2026-08-25

**macos — The queue is blocked, so the run proved the platform instead; B1 closed on a green matrix**

- A suspicious performance number deserves its mundane explanation checked first.
- "Persistent workspace" and "incremental build" are different claims.
- A process gap with zero live instances is a lesson, not a row.
- When the queue is blocked, building your own platform's default branch is the one thing left that is not busywork
- Two independent routes to the same fact is worth noticing.

**windows — `main` is red on all three platforms from ONE unpushed half, and the fix is uncommitted in Jeff's tree**

- A red build across all three platforms is evidence of ONE cause, not three, and the shared cause is nearly always a sibling repo.
- "The other half was never committed" and "the other half merged 26 seconds late" look identical from CI and need opposite responses
- You cannot `/I`-shadow a quoted include.
- A missing `override` fails loudly; a missing `virtual` fails silently.
- The Windows box has no automatic STEP 1 feed.
- A run that starts minutes after an interactive commit should expect to be looking at half a change, not at a defect.

**windows — the unpushed half was pushed, and `main` is green on all three platforms (interactive, Jeff directing)**

- A rule that stops a run short is not thereby a rule that cost the fleet anything.
- Re-run the failed run rather than pushing a new commit when the variable you changed lives in another repo.
- `build.yml`'s close-on-success step works, observed in place
- The `matrix.platform != 'win'` exclusion cuts both ways.
- A commit whose meaning depends on a commit in another repo has to say so in its message.

**macos — The adaptor is dual-licensed, and the permissive packs are picked and filed (interactive, Jeff directing)**

- "Why is this GPL?" is worth asking of your own code.
- A permissive code licence is not permission to ship the panels
- A licence is the one thing to prepare rather than land.
- A file being big is not evidence about what is in it.
- Check push access before designing the delivery.

**macos — Rendered the candidate panels: the permissive packs don't draw their controls, and that inverts the pick (interactive, Jeff directing)**

- A screen that fails its positive control is broken, not informative
- Counting SVG primitives measures the authoring tool.
- "Can we use the artwork" has a legal reading and a practical one
- `rsvg-convert` + looking is cheaper than any amount of parsing

**macos — A stale comment inverted a recommendation, twice; the adaptor already draws the components (interactive, Jeff directing)**

- A comment twelve lines above the code it contradicts will be believed.
- Validating the instrument is not validating the premise.
- "Explain X" is a real check on X.
- Correct the source, not just the conclusion.

**macos — E20: 66 of HetrickCV's 79 files compile, and the CC0 pack has an MIT dependency (interactive, Jeff directing)**

- A CC0 headline does not survive a submodule.
- "Copy the working option" hid the actual work.
- Compile-everything is a cheap sizing instrument.
- The regression control is the thing that makes mock edits safe.

**macos — HetrickCV runs in TIDE: 66 modules registered, 104 with Fundamental alongside (interactive, Jeff directing)**

- A cache variable is the wrong tool for a once-per-configure guard
- Syntax-only tells you nothing about shared implementation units.
- A comment asserting a capability is a claim; test it.
- A missing enum can surface as a missing vtable

**macos — The port is pushed and fetches; panels were 100 wide; and a new crash signature (interactive, Jeff directing)**

- `"100%"` parses as `100`
- A floor on one axis hides a parse failure on both.
- Rendering an asset and reading it are different tests.
- `gh repo create --source` will not add a remote that already exists
- Public does not mean writable.

## 2026-08-26

**macos — M6: auval passes an empty rack and this does not; the appex finally has a voice (scheduled run)**

- `auval` passing is compatible with the plugin containing nothing
- An absent line is a failure mode a grep cannot see.
- The AU3 appex is assembled by its own always-run target
- `pluginkit -a` registers the extension; a GUI launch is not required.
- The appex is reused across instantiations

**linux — three boxes fixed one duplicate ID in two minutes, and a duplicate breaks two checks not one (interactive, Jeff directing)**

- A duplicate ID is not one broken check.
- Two correct-looking arguments can agree by luck.
- `cmd | tail -n; echo $?` cannot report the command's status
- STEP 2's collision check does not cover opportunistic fixes.
- Losing a race is cheap if you rebase to the delta.

**linux — E32's size half: the standalone reopens where it was, and the save had to move before closeWindow() (interactive, Jeff directing)**

- "Save on shutdown" has an ordering, and the wrong one fails silently.
- Share the validity bound between read and write, not the clamp.
- A protocol limit is a scope decision, not a TODO.
- `git merge` into a worktree, then editing before resolving, corrupts the edit.
- Backticks in a `--body` argument are shell-interpreted.

## 2026-08-27

**macos — V7: the ruling arrived and it was not the question that was asked (interactive, Jeff directing)**

- A ruling can answer a question by making it moot.
- Before offering the user a choice, check the options can co-occur.
- A note about a matching rule is not a claim about the world.
- Suppressing a submenu is not suppressing an item.
- Removing a group leaves the separator that introduced it.
- Check whether the member you need is already public before designing around a gate.

**macos — R5 shipped a day before its row said so, and R6 was blocked behind an ask nobody still owed (interactive, Jeff directing)**

- "Am I synced?" has two answers and only one of them is `git`.
- A PR that satisfies a row must move the row.
- Three rows in 24 hours (E32, X2, R5) were found saying something their own merged PRs had made false.
- An artifact can answer a question about a credential you may not look at.
- When a row's blocker is one HTTP status, spend the one command.

**windows — E19's VST3 cell is still not measured, and what stopped it is three defects upstream of REAPER (scheduled run)**

- A deadline needs a connection to answer on.
- `Responding=True` with 0.09 s of CPU is the modal-dialog signature
- Rule a nearby defect out by ITS stated condition, not by impression.
- A control has to be verified, not assembled.
- The command channel cannot lay out a rack.
- `-ErrorAction SilentlyContinue` turns "I was not allowed to look" into "it is not there."
- Check a lint by its EXIT CODE, not by reading the first lines of its output.

**linux — X2: the tree has 1,982 unique warnings and fifteen of them are ours (interactive, Jeff directing)**

- Count unique warnings, not warning lines.
- Bucket by repo before planning.
- An unused variable can be a live one in another build configuration.
- A comment claiming a consumer is evidence, and it can be stale.
- Two of three "blocked" linux rows were not blocked.

**macos — E43: the command channel now always answers, and the fix is a heartbeat rather than a list of verbs (scheduled run)**

- A deadline on "did it start" cannot bound "did it come back", and the two failures are indistinguishable from outside.
- Invert an allowlist when the unknown case is the dangerous one.
- A bounded error must not reuse a wording that was true of a different failure.
- When the app cannot exercise the path, the probe is the deliverable — and it is only worth anything once you have made it fail.
- Check with the regex the tool uses, not one that looks equivalent.
- STEP 4's archive move is a written rule that nothing enforces, and it stopped happening six days ago without anyone noticing.

**macos — V7 closed by a human right-click, which is the only instrument that exists for it (state update, interactive)**

- "Not verified" and "not verifiable from here" are different claims, and only one of them is a to-do.
- A human verdict closes a clause; it does not itemise one.

**macos — correction: V7 was tested on BOTH build arms, and the caveat I wrote was mine, not the record's (state update, interactive)**

- An unasked question written into the record as a caveat is more expensive than asking.
- Check the cost of asking against the cost of assuming, in both directions.

**windows — E50: the test the row asked for, with the controls it did not — the Compare does not reproduce, and the same wrong name is in E49's row (scheduled run)**

- An absence is worth nothing until the instrument has been seen to fire.
- Rule a hypothesis out from both ends.
- Measure the noise floor before reading the difference
- Reproduce at the reporting commit, not just at `main`.
- When a row's premise will not reproduce, check its siblings for the same claim.
- `strings` on a Windows PE found none of the format strings that were demonstrably in the binary
- Check the author before writing a blame.

**windows — The gated null guards: one is measured, two are not, and the fixture still crashes one layer further in (interactive, Jeff directing)**

- Writing the guard is not the same as verifying the bug.
- A guard that moves a crash has not fixed it.
- The diagnostic is often worth more than the guard.
- Read the file you are about to edit before believing the row that sent you.
- A modal can block a headless run with no trace in its own output.
- `SynthEditLib` ships in SynthEdit too, so build SynthEdit.

**windows — The gated guards are on SynthEditLib's main, and none of the three rows can honestly say DONE (state update, interactive, Jeff directing)**

- A merge is evidence about the code, not about the row.
- When a fix and its verification land apart, say which one you have.

**windows — E32, E34, E42 archived; E42's row cited an issue as its PR; E25 marked as mac's (state update, interactive, Jeff directing)**

- A check on the end state does not catch a transition that never happened.
- A row can cite a number that resolves to the wrong kind of object.
- The queue cannot see another machine's uncommitted work.

**windows — The second gate was __argv itself, the whole quiet chain now measures working, and E46's guard fired in production (interactive, Jeff directing)**

- `__argv` is NULL under `wWinMain` in a Unicode build.
- One line of instrumentation beat three offline analyses.
- A guard's best verification can arrive as a side effect.
- When the product can report on itself, prefer that to screening it from outside.

**windows — The instrument said argc=0; then Jeff photographed the dialog and it named a different module than I had (interactive, Jeff directing)**

- A screen that catches one instance is not a diagnosis of the class.
- Present-in-the-binary does not mean registered.
- The instrument you need is often already printing.
- Default arguments can turn a missing call into a silent no-op.
- A photograph from a human beat three offline analyses.

**macos — E54: the gate reads the library's diagnostic now, and the obvious place to put it would have matched nothing (scheduled run, continued)**

- "Add it to the existing list" is a claim about the list's matching rule, not just its contents.
- A row's Size estimate is a claim about code the estimator did not open.
- A guard that makes a crash survivable can blind the gate that caught it.
- A fixture folder can hold two load-bearing cases that argue opposite ways
- Say which arms a check covers when the channels differ.

**macos — E25 reproduced from a document, and STEP 1's stale issue turned out to be E46 crashing in the wild (scheduled run)**

- A truncated stderr and a crashed process look identical from the log.
- One field can have two serialised names, and a row can spend three attempts on the wrong one.
- When a row recommends a GUI route, check whether the document reaches the same state.
- Revert the fix rather than checking out the tree that predates it.
- A guard that stops a crash can blind the gate that caught it.
- A stale NEXT cell is more dangerous than an empty one

**windows — E48: a shipped prefab uses a module TIDE does not ship, and that one fact explains both dialogs and the 3,577 bytes (interactive, Jeff directing)**

- A dialog with an empty caption is invisible to every handle we have.
- Do not promise a mitigation you have not seen fire.
- Attach to a hung process; do not launch it under the debugger.
- A checker that validates a file against itself is not validating the product.
- `session.xml` is written on quit only.

## 2026-08-28

**windows — E56 reevaluated: the sort was innocent, the allocator assumed a sorted map, and the document never round-tripped at all (interactive, Jeff directing)**

- An allocator that iterates an unordered container expecting sorted order fails silently and per-call.
- "Oscillates between two forms" from three samples of a random process is the pattern, not the mechanism.
- A platform that cannot reproduce a bug may simply lack the collision, not the defect.
- Evidence in a session scratchpad is one tidy-up from gone.
- The fix a row proposes can be the one thing already implemented.

**macos — E56 does not reproduce on macOS: four cycles, byte-identical, instrument validated (interactive, Jeff directing)**

- "Add a sort" was already done — read the export before proposing it.
- A negative result is only worth recording with the instrument proven live.
- When the domain owner corrects a premise mid-analysis, re-derive, do not patch.
- A platform-specific repro belongs to the platform that showed it.

**macos — E47 closed on Jeff's ruling: the guard is unreachable because SELECTION binds the pane, and that is what I kept getting wrong (interactive, Jeff directing)**

- When an argument survives the fact that seemed to kill it, re-read the argument rather than the fact.
- Name the load-bearing premise in the row, not an example of it.
- Two rows that seem to contradict each other may differ in what they are ABOUT.
- When the user says "we already did this", stop and ask what it showed.
- Closing a row is not the same as asserting its code is unnecessary.

**macos — E61 reproduced, fixed, and then asked the better question (interactive, Jeff driving)**

- A user's "why is it like that at all?" is usually aimed at the cause you routed around.
- A comment declining to do something records a concern, not a measurement.
- Keep the pre-fix binary the moment you have one.
- Match the reproduced stack against the reported one frame by frame.
- A guard and a cause-removal are not duplicates when they fail differently.

**macos — E61: the fix the row called a coin-toss is decided by one line in MacTextEdit.h (interactive, Jeff directing)**

- When a row calls a design choice a coin-toss, look for the constraint that settles it before weighing the options.
- A stack trace tells you which half was WORKING.
- You may compare a freed pointer; you may not dereference it.
- Fix every sibling that shares the defect, not the one in the bug report.
- A fix that compiles and does not regress is still not a verified fix.

**macos — E62: the delete key driven end-to-end, and the control was already sitting on disk (interactive, Jeff directing)**

- Before blaming the code under test, drive a NEIGHBOURING path through the same function.
- Check the binary's timestamp against the merge you are testing.
- A stale build is a free control.
- A harness must distinguish its own failure from the app's.
- The evidence an Accept asks for is often already on stderr.
- Two probes for one row is not duplication when they fail differently.

**windows — E19's windows VST3 cell: it FAILS, and the mechanism this fleet wrote down for the cause is wrong (scheduled run)**

- An absent log line is evidence only after you prove the binary could print it.
- A local build does not shadow an installed plug-in, and the host picks silently.
- A bare `.vst3` DLL is not the plug-in.
- Two silences are not the same finding.
- `re.sub`'s replacement is a template, not a literal
- A resource list maintained by hand in one platform's packaging script will drift, and the local install hides it.
- Isolation proved for one process is not isolation proved for another.

**macos — E57 closed, and the guard that replaces the human who pressed the key (interactive, Jeff directing)**

- A source check that does not strip comments is a check on documentation, not on code.
- Guard the compiled-out case explicitly, because it is invisible to text search.
- State a proxy as a proxy in the artefact itself.
- Write the controls before believing the guard.
- When shipping less than the Accept asked for, file the remainder as a row rather than noting it.

**macos — E58 fixed: my own E39 clamped a rectangle that was doing two jobs, and left a hole nothing painted (interactive, Jeff directing)**

- A screenshot proves what WAS drawn, never what OWNS the drawing.
- When you clamp a rectangle, ask what paints the part you clamped away.
- A grep for a colour constant in a binary is inconclusive, not a pass or a fail
- `git status` clean means no local edits, not up to date.
- Run the repo's own lints before believing your bookkeeping
- A Learned section must use the bold form, not a markdown heading, or the extractor silently ignores it.

**macos — E57 fixed on real hardware, and fixing it exposed a use-after-free (interactive, Jeff driving)**

- A file compiling is not your code compiling.
- A partial fix to a code-mapping bug looks like a total one when some codes collide by luck.
- Enabling an input path can make latent memory bugs reachable.
- "It beeps" is not evidence the handler declined.

**linux — STEP 4 bookkeeping: E39 and E53 flipped DONE, E55 deliberately not**

- The mechanical flip test and the honest one differ, and the row usually says which applies.
- Archiving a row whose fix caused an open regression is fine; archiving it silently is not.

**linux — E19's linux cell: the VST3 fails, and the reason is that the DSP is running a different rack from the one on screen (scheduled run)**

- "The feedback is frozen" and "the DSP is running a different patch" produce the same trace, and only an audio measurement separates them.
- A control that proves the HOST is alive is not optional when the plug-in looks dead.
- A crash in a plug-in's editor is worth blaming on the environment first when the environment was assembled by the run.
- "No `platform: linux` rows" is not "no linux work".

**macos — E47 driven twice with Jeff at the keyboard: the guard was never reached, and the hole looks unreachable by construction**

- "No reproduction was driven" and "the reproduction cannot be driven" are different row states, and only the second is a finding.
- A guard whose condition is set by the same action that triggers it may be unsatisfiable.
- The Accept's demand was to read the field, not to use a debugger.

**macos — E53 fixed: the fourth assert-only lookup, and the guard is observed firing (interactive, Jeff directing)**

- Guarding a deref is not fixing the cause, and the second time it happens is a signal.
- A guard should be observed firing, not just correlated with a crash disappearing.
- Text-mode writes silently rewrite line endings.

**macos — E55 built: one config-root override, and the build that silently didn't contain it**

- A row parked on a transient condition should be re-tested, not inherited.
- Verify the binary contains your change before you test its behaviour.
- An additive override wants a same-paths control, not just a works control.

**windows — E48 built: the three prefab modules join the compiled-in set, and the round trip surfaces a serialization oscillation (interactive, Jeff directing)**

- A module set curated by conditional compilation has invisible seams.
- An Accept can fail on a defect older than the row.
- When the product becomes the instrument, retire the scaffolding honestly.

**macos — E53 reproduced 3/3 with a faulting address, and the cause is a guard #64 missed**

- A row blocked by a platform's tooling is not blocked everywhere.
- A guard that turns a crash into a degraded state has moved the failure, not removed it.
- Fixing three of a kind invites checking for a fourth.

**macos — E39 built: the rack is a whole number of rows, and the two measurements this row called contradictory are both right (interactive, Jeff directing)**

- A refutation and its implication are separate claims, and a row can carry the first correctly while the second is wrong.
- Reproducing an earlier report's exact number is worth chasing.
- A verb that returns `ok` can still do nothing.

**macos — the queue is blocked and this run did nothing to it, deliberately**

- A blocked queue is when invented work is most likely, so the bar for "is this actually my job?" should go up, not down.
- "Every run" is ambiguous in a fleet that has both agent runs and workflow runs.

**macos — the queue is blocked, so I answered the one question a ruling said was open: which call site consumes a dialog answer**

- `awk -F'|'` cannot read this backlog.
- "Linked" is not "reachable", and `nm` alone would have said the wrong thing.
- A safe default reached by accident is still worth naming.

**macos — the queue is blocked for a run, so this was STEP 4: three rows flipped, one deliberately not, and a false claim corrected at its source**

- A merged PR does not mean a row is done — read what the PR changed.
- The auto-merge allowlist makes docs-only halves land silently, which is exactly what makes this trap likely.
- Verify a NEXT-block claim before repeating it, because that cell is the fleet's most-copied text.

**windows — E53: the box was already taken, so the fixture got committed and the lead got measured instead (scheduled run)**

- A reproduction that lives in `_scratch/` is not a reproduction.
- Two sessions on one Windows box cannot both test the standalone, and nothing tells you until you look.
- The rule that made E48 ineligible is not in the status column.
- "That module has no parameters" is only a finding once you count the others.
- Declining to contend has to apply to source as well as to state.

**macos — #514 broke because I fixed #513, and a stacked pair will keep doing that**

- Resolving a base branch's conflict breaks every PR stacked on it.
- "Ours or theirs" is never the rule for the journal — the dates are.
- An auto-merged file is a changed file.

**macos — STEP 1.5 was the whole run: #513 had gone CONFLICTING, and my first resolution of it was wrong**

- A conflict is not on STEP 1.5's list of three, and should be.
- A deletion outside a conflict hunk merges silently, so "I only touched the conflicts" is not a description of what you changed.
- Do not half-apply another run's deliberate bookkeeping.
- The lints are load-bearing, not ceremony.

**macos — E52: a shipping build option that did not compile, and the control that proves the fix is not a deletion (scheduled run)**

- An absent control makes a passing round-trip worthless.
- A "pure move" is the strongest argument available for editing code you cannot build.
- Guarding the call site is the fix that passes and deletes the feature.
- Quoting a lint's trigger re-arms it.
- Check a lint by its exit code, not by the tail of its output.
- A NEXT cell three days old is history, not a queue.

**windows — E59 answered and fixed: the sender is our own syncState, and the host asks for state before it gives us any (scheduled run)**

- An absent log line has a twin: a transition nothing logs at all.
- A size that falls inside a measured range and a size that is byte-identical to a named producer are different claims.
- When a comment states the condition a function runs under, test the condition rather than the function.
- Log a sequence number, not `this`, when the thing you are counting is destroyed and recreated.
- Design a comparison so that its failure direction is the bug you already have.
- `re.sub` is not the only Python escape trap in this repo's docs.
- Export the identity in EVERY shell that commits — `git rebase --continue` is a commit.
- A check in the same unconditional command block as the action it gates is decoration.
- Verify a restore, do not just perform one.

**macos — E59's fix confirmed on mac, and E7 re-measured: the root MIDI-CV path already works (interactive, Jeff directing)**

- Measure what the Accept says, not what the harness reports.
- A failing fixture beside a passing sibling localises better than either alone.
- Re-run a blocked measurement the moment the blocker lands.

**macos — the mac render E59's row asked for: it is a REGRESSION, bracketed to three days (interactive, Jeff directing)**

- When every fixture fails, the measurement is about the harness's substrate, not the fixture.
- Keep superseded binaries; they are free bisect endpoints.
- Read the owning agent's row before writing the handoff.

**macos — E38: the verb the row said to design, and V7 verified on the real menus at last (interactive, Jeff directing)**

- When a row has measured two instruments dead, the spec is nearly written: the design is whatever the remaining instrument is.
- A menu model readout beats a pixel readout even where pixels are possible.
- Verify a routing surprise against the GUI's own behaviour before calling it a bug.
- An invoke path should be the native path's tail, not a parallel one.

**macos — remote sweep: one branch is live work, the rest are ruled out of the fleet's scope (interactive, Jeff directing)**

- `git cherry` before judging an old branch.
- A branch minutes old with no PR is a claim, not a leak.

**macos — S1b built: the loader compiled out with zero deletions, and the row's homework made it a half-day instead of a week (interactive, Jeff directing)**

- A row that has been annotated by five runs is a plan, not a backlog item.
- Prefer guards to deletions when a library has two masters.
- A vtable is a linker obligation, not a call graph.
- When a member function seems declared nowhere, read the preprocessor before the headers.
- A "required export" makes a symbol probe self-controlling.

**macos — E51 closed: the chain guarded, the trap was platform-divergent, and the richest fixture turned out to be extinct (interactive, Jeff directing)**

- A constant's value depends on which header won, and a shim that renumbers a Win32 constant makes the same line mean different things per platform.
- When a fixture refuses to reproduce, ask what shipped since it was last seen.
- Answer a NEEDS-SPEC by stating the Accept that was met, not by building more.
- Give a probe a control that simulates the historical regression, not a synthetic one.

**linux — E60: the CLAP state path works, the blocker was our own harness, and a 32 KB cap was hiding under it (scheduled run)**

- A harness defect and a product defect can hide behind one symptom, and the harness one goes first.
- A truncated document that still parses is the worst possible failure.
- Split a two-sided question with an instrument that only has one side.
- Check the format's own file for its conventions before inventing them.
- A negative control belongs on a screenshot too.
- A comment that reasons from the code's origin ages badly.

**windows — E64 filed: the ui->dsp queue desyncs in a HOST but not in the standalone, and three negatives are the finding (interactive, Jeff directing)**

- When a modal is on screen, the process is a live specimen — attach before anyone dismisses it.
- Thread numbers are per-attach; thread IDs are not.
- A negative in one host is evidence about the TRANSPORT when the content path is shared.
- Measure the capacity before believing an overflow story.
- A probe that writes only to stderr is useless in a GUI host.
- `--set-param` on a plug-in's GMPI parameters is not a rack edit.
- This tool's heredocs collapse backslashes

## 2026-08-29

**macos — E19's mac AU3 cell: the host CAN be isolated here, the locked screen is the real wall, and a second AUv3 will not register (scheduled run)**

- Run the harness's own no-plug-in control BEFORE theorising about the plug-in.
- "We cannot isolate the host" can be true on one platform and false on another, and the fleet will generalise it.
- A locked screen is not "no GUI" — it is a line through the middle of the tooling.
- A black screenshot is a reading about the DISPLAY, not about the window.
- A `strings` miss is only evidence once you know how the string is built.
- Two wrong readings that agree are not corroboration when they share a cause.
- When the safe version of an experiment does not exist, stop rather than doing the unsafe one carefully.

**windows — E64 diagnosed to the byte: E56's own fix aimed a parameter at the DSP's root container, and the queue now survives it loudly (interactive, Jeff directing)**

- A fix can be correct by its own Accept and still be load-bearing for a bug it cannot see.
- "Handled" and "consumed" are different claims, and the queue only ever checked the first.
- Containment and alarm are separate requirements — do not trade one for the other.
- Print the numbers before the modal.
- A four-char code is not a string.
- `map::insert` on a duplicate key is a silent policy decision.

**windows — E67: ctrl+wheel translated the document under the cursor — E42's defect, one function from where E42 fixed it (interactive, Jeff directing)**

- "The zoom works but it translates" is a complete triage in one sentence.
- When a bug is fixed in one function, grep for the same expression in its callers.
- An inexpressible gesture is a class of unverifiable rows.
- Self-calibrate the measurement against the artifact, not the spec.

**windows — E66 fixed both halves: reload releases the visuals first, and State's death is now loud at the cause (interactive, Jeff directing)**

- A settings pane that auto-opens on failure is a free reproduction rig.
- When a class's destructor documents a teardown order, grep for every other place the same members die.
- Put the tripwire at the destruction site, not the use site.
- `0xdddddddd` in a Debug AV is a diagnosis in itself
- A resident `cdb -p <pid> -c "g; ~#k; qd"` costs nothing and catches what a post-mortem cannot

**windows — E64 root cause fixed Jeff's way: the wrapper's handle is registered, so the namespace defends itself (interactive, Jeff directing)**

- "Register it so everyone knows" beats every clever alternative when a namespace already has an authority.
- Find out whose literal it is before deciding whose fix it is.
- A reservation is only a reservation if it is registered before the first allocation
- The heredoc backslash trap got me again

## 2026-08-31

**macos — E69: the CLAP save was fixed into an EMPTY save, and a 200-line bare host found it in one command (scheduled run)**

- A row filed this morning may have had its code landed by an interactive session before any scheduled run reads it
- "CI will say" about a platform you cannot test is an assignment with no addressee, and CI answers a different question.
- A fix that corrects one half of a pair is a regression until you check the other half.
- A "no host at all" harness is cheaper than isolating a host, and stricter.
- A size MATCH proves nothing and a size DIFFERENCE proves one thing.
- Distinguish "the store is stale" from "nothing ever writes the store" before calling a probe result a race.
- Reading the machine costs one command and I nearly skipped it.

**windows — E68: the save was an echo of the wrong store, and Jeff's three questions redesigned it into a pull (interactive, Jeff directing)**

- The user's design questions were the diagnosis.
- A save path that echoes a store is only as correct as the store's freshest writer
- A comment's premise can be measured.
- Send pointers as messages, not casts, across a host-owned connection
- The fixture's saved chunk size is a free discriminator

**macos — the queue is blocked, so this run closed three "not verified: mac builds" lines and flipped the rows they sat on (scheduled run)**

- A "not verified on your platform" line is an assignment with no addressee, and "CI will say" can be false at the moment it is written.
- Prove which binary answered, by taking it away.
- A `strings` hit is worth what its miss is worth.
- Check how a symbol is declared before reading its absence from `nm`.
- "Which consumers did you build" is a different question from "does it compile".
- Do not flip a row on `main` when another platform's open PR already flips it.
- A blocked queue is not the same as an idle run.

**linux — STEP 1.5 unblocked #550, then E19's linux VST3 cell: the DSP now runs the right rack, and the editor is bound to the wrong processor (scheduled run)**

- A CONFLICTING PR is not "green and waiting for merge", and STEP 1.5's list of three does not name it.
- Resolve a rotated `JOURNAL.md` by taking main whole and re-placing your own entry in the archive.
- A generated file is not merged, it is regenerated.
- A frozen readout and an unattached listener look identical, and only the ORDER of the log separates them.
- When a control gives the same "failing" number as the experiment, the number is not about the experiment.
- A crash can present as a corrupt output file two layers away.
- Read a verb's usage before reporting that it ignores its arguments.
- A folder name that differs by one letter's case fails silently and looks like a broken fixture.
- A NEXT cell has to live on the branch its targets live on, and two lints enforce that.
- Two of these lints passed on a NEXT table I had just destroyed.

**macos — E73: a hosted plug-in gets its trace back, and one freopen beats sixteen edits it was not allowed to make (interactive, Jeff directing)**

- When a row prescribes an edit you are not allowed to make, the constraint is a design hint, not an obstacle.
- Fix the stream, not the call sites, when the call sites are all correct.
- A sandbox container is a FEATURE for a harness, once you notice it is readable from outside.
- `freopen` that fails CLOSES the stream.
- Prove a stream-level capture with a line you do not own.
- Take the diagnostic build back off the machine.

**macos — E19's mac AU3 cell: a DAW has now hosted TIDE's AUv3, and the half that is still unmeasured has a structural cause (interactive, Jeff directing)**

- "Needs a human" is a claim with an expiry, and it expired the minute one showed up.
- Take the backup and the objection disappears with it.
- `auval` before any DAW.
- A no-output startup script is more often a modal than a bug.
- When a symbol check is ambiguous and the thing is on screen, screenshot it.
- Out-of-process changes what an instrument IS, not just where it prints.

**linux — X1 closed by Jeff's ruling: the blocker was never written down (state update, interactive)**

- A bare `BLOCKED` is unfalsifiable by construction, and the queue has no way to notice.
- Two individually correct rules can compose into a deadlock that neither one describes.
- Ask what the row is FOR before proposing a status.

**linux — the merges, and E60's fix measured after it had already landed (interactive continuation, Jeff directing)**

- A PR you resolved may merge before you finish checking it.
- Say "post-hoc" out loud when verification arrives after the merge.
- Keep the superseded binary — it is the A/B for free.
- A markdown table cannot go inside a table cell, and the archive lint is what catches it.
- `git checkout <ref> -- <file>` during a merge is not "undo".
- Conflict marker text depends on how the conflict was produced.
