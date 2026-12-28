# Last 1 Year

[![GitHub stars](https://img.shields.io/github/stars/Neeeophytee/last-1-year?style=flat)](https://github.com/Neeeophytee/last-1-year/stargazers)
[![skills.sh installs](https://skills.sh/b/neeeophytee/last-1-year)](https://skills.sh/neeeophytee/last-1-year)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Validate skills](https://github.com/Neeeophytee/last-1-year/actions/workflows/validate.yml/badge.svg)](https://github.com/Neeeophytee/last-1-year/actions/workflows/validate.yml)
[![Subscribe — Web After AI](https://img.shields.io/badge/Subscribe-Web%20After%20AI-FF6719?style=flat&logo=substack&logoColor=white)](https://webafterai.substack.com/)

**What did you get better at this year that never made it onto a task list?**

Turn a handful of dated notes, calendar entries, commits or journal excerpts into a year you can revisit. Choose one of 17 independent skills or start with [the complete review](skills/last-1-year/SKILL.md).

> Review my 2026 using only these notes. Show where the evidence is thin, find one change I might have missed and give me a private Markdown draft. Use roles instead of names.

## Try it with fictional records

- **Feb 8 · note A** — I spend Friday mornings rebuilding the weekly report.
- **Apr 19 · log B** — The first automated report ran. I still checked every row.
- **Jul 12 · note C** — A teammate ran the report while I was away.

**A quiet win** — By July someone else had run a process you described doing yourself in February [A, C]. The April automation may have helped [B]. We cannot tell how many hours it saved.

Using Obsidian? [Try the sample vault and annual review template](examples/obsidian/README.md) with four fictional notes. No community plugins required.

## Ten ways to look back

| Skill | Use it to |
|---|---|
| [year-timeline](skills/year-timeline/SKILL.md) | Build an annual timeline of milestones, setbacks and turning points. |
| [time-audit](skills/time-audit/SKILL.md) | Audit a year of calendar or time logs against stated priorities. |
| [quiet-wins](skills/quiet-wins/SKILL.md) | Surface overlooked progress, maintenance or skills developed during the year. |
| [unfinished-projects](skills/unfinished-projects/SKILL.md) | Review stalled, paused or abandoned goals and decide what to revisit. |
| [year-dashboard](skills/year-dashboard/SKILL.md) | Build a dashboard with traceable counts and chart suggestions. |
| [decision-ripples](skills/decision-ripples/SKILL.md) | Trace which decisions had lasting or disproportionate effects over the year. |
| [recurring-patterns](skills/recurring-patterns/SKILL.md) | Identify repeated annual patterns in progress, distractions or recurring obstacles. |
| [thinking-shifts](skills/thinking-shifts/SKILL.md) | Compare earlier and later beliefs, questions, interests or demonstrated skills. |
| [people-who-helped](skills/people-who-helped/SKILL.md) | Reflect on contributors, collaborations or people to thank after a year. |
| [future-letter](skills/future-letter/SKILL.md) | Draft a private letter to your future self based on annual review findings. |

## Revisit your AI conversations

Start with selected, redacted chat excerpts or readable text, Markdown or JSON exports. If your agent supports history search, explicitly choose which conversations it may search. These skills do not sign in to chat services.

- [ai-conversation-archaeology](skills/ai-conversation-archaeology/SKILL.md) traces a topic across chats and separates suggestions from decisions and outcomes.
- [learning-trajectory](skills/learning-trajectory/SKILL.md) compares early and later attempts at similar tasks, accounting for help received.
- [forgotten-ideas](skills/forgotten-ideas/SKILL.md) looks for unresolved ideas and checks for later progress before suggesting a small experiment.

> Review my selected newsletter chats. Which ideas did I act on, what did I learn to do myself and which experiments still look worth trying?

## Before and after the review

- [review-coverage](skills/review-coverage/SKILL.md) checks which parts of the year your sources can represent.
- [last-1-year](skills/last-1-year/SKILL.md) assembles a single Markdown review. It works without the other skills installed.
- [year-over-year](skills/year-over-year/SKILL.md) compares a saved review with the next year, allowing for differences in coverage.
- [Hermes Wrapped](skills/hermes-wrapped/SKILL.md) turns selected Hermes sessions into a shareable offline HTML report. [Setup and usage](INSTALL-HERMES.md)

## Install

```sh
npx skills add Neeeophytee/last-1-year --skill last-1-year
```

Use `--list` in place of `--skill last-1-year` to explore all 17 skills.

### From a local checkout

Run from the repository root to inspect the catalog, then choose a skill.

```sh
npx skills add . --list
npx skills add . --skill last-1-year
```

Claude Code and Codex plugin manifests and local marketplaces are included. For manual installation, copy the selected folder under `skills/` into your agent’s skills directory. Keep the whole folder, including the Hermes Wrapped renderer.

## Keep personal records private

Start with a few redacted excerpts. Keep exports and reviews outside this repository. A local skill file does not guarantee local processing. Choose a model and environment suitable for your records. These instructions guide behavior, and cannot enforce access controls.

[Examples and evaluation cases](evals/README.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
