I drafted two emails, each with a day-4 follow-up. Nothing was sent.

| Company | Batch | Why them | Published contact |
|---|---|---|---|
| [Boxes.dev](https://www.ycombinator.com/companies/boxesdev) | Fall 2026 | Runs Claude Code and Codex unmodified on cloud machines; [changelog](https://boxes.dev/changelog) updated today | hi@boxes.dev |
| [Mosaic](https://www.ycombinator.com/companies/mosaic-inc) | Summer 2026 | Shared memory for teams across Claude Code, Codex and other agent sessions | contact@mosaic.inc |

**Boxes.dev**, subject "Break my Claude-Codex setup?"
> Hi Boxes team,
>
> Your December 8 changelog put a built-in VS Code IDE in beta on every devbox, and you run Claude Code and Codex unmodified. I made ECX, a free open-source setup giving those two one shared memory, plus guards and phone access. In a small test, the pair solved 3 of 6 hard SWE-bench issues; either agent alone solved 2.
>
> Would you try it and tell me what breaks?

**Mosaic**, subject "Shared memory, Claude and Codex"
> Hi Mosaic team,
>
> Your YC launch describes going from a live coding environment to a product built around centralized agent sessions. I made something neighbouring: ECX, a free open-source setup giving Claude Code and Codex one shared memory, with guards and phone access. In a small test, the two together solved 3 of 6 hard SWE-bench issues, versus 2 for either alone.
>
> Would you try it and tell me what breaks?

**Before you send**
- **Add the repo link.** Both emails and follow-ups have a `[repo link]` placeholder, and they are signed "Saksham".
- **Check your numbers.** I used 255 tests and 3/6 vs 2/6 as you gave them, without checking either. The gap is one issue out of six, so I wrote "in a small test". Expect to be asked which issues, models and time limits you used.
- **Expect some overlap.** Boxes already has phone apps and Mosaic sells shared memory, so either could see ECX as competing. The drafts ask only for feedback.
- **Platform fit is untested.** I don't know whether ECX runs on a Boxes cloud machine, and the drafts don't claim it does.

**Companies I passed over**
- **Medley:** its [site says](https://www.medley.sh/maintenance) it is no longer maintained.
- **Runtime:** its [company page](https://www.ycombinator.com/companies/runtime) now pitches agents for payment teams.
- **Omnara:** it now pitches [a platform for managed agents](https://www.omnara.com/) rather than tooling for Claude Code and Codex.

Files are in `outbound/`:
- `drafts.md`, including the follow-ups
- `leads.csv`
- `offer.md`, where "who it is for" is my inference
