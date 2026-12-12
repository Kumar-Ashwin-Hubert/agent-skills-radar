# Agent Skills Radar

A weekly, evidence-based ranking of trending agent skills (SKILL.md packages for Claude Code, GitHub Copilot, Codex, Cursor, Gemini CLI and similar agents). It tracks GitHub, skill registries, Hacker News, Reddit, YouTube and X, ranks skills by momentum rather than opinion, and flags any publicly reported security concerns.

- Website: https://kumar-ashwin-hubert.github.io/agent-skills-radar/
- RSS: https://kumar-ashwin-hubert.github.io/agent-skills-radar/feed.xml
- Latest report: [reports/2026-12-12.md](reports/2026-12-12.md)

## Top 5 this week (week ending 12 December 2026)

| Rank | Change vs last week | Skill | Section | Why it's trending |
|---:|---|---|---|---|
| 1 | new | [icm-architect](https://github.com/RinDig/icm-architect) | Agent-Building & Meta-Skills | +5,300 stars in 7 days (HotSkills Rising, 7 Dec); 11,350 now; explainx.ai feature (6 Dec): about 2,810 stars in a single day |
| 2 | up 3 | [unslop-anything](https://github.com/erkamyaman/unslop-anything) | Frontend & Design | +1,988 stars since last week's report (+124.2%); 3,588 now; HotSkills Rising (+1.9k, 7 Dec); StackPicks pick for everyday coding (8 Dec) |
| 3 | down 2 | [papercraft](https://github.com/xikhar/papercraft) | Media & Video | +2,136 stars since last week's report (+92.9%); 4,436 now; #3 on skilld's X-mentions chart (12 Nov–12 Dec) |
| 4 | new | [Gemini DemoLab](https://github.com/google-gemini/demolab) | Frontend & Design | +2,656 stars since 5 Dec (Aitopkit, approx.) (+56.5%); 7,356 now; #2 on skilld's X-mentions chart (nano-banana-parallax) |
| 5 | new | [tear](https://github.com/anomalyco/tear) | Testing & QA | 1,538 stars since it was created on 10 Dec |

## Headline trends

- Meta and structure skills took the top spot: icm-architect, which turns a process into a folder-based agent workspace, gained 5,300 stars in 7 days (HotSkills) and now has 11,350.
- Anti-"AI slop" design is still climbing: unslop-anything more than doubled (+1,988 stars, +124.2%), and Google's Gemini DemoLab design skills added about 2,656 stars since 5 Dec.
- Creative and media skills are still strong but cooling at the top: papercraft +92.9% (down to #3), OpenGame +2,457 stars, HyperFrames +6,176 stars while its top skill's installs dipped to 11.1K.
- Enterprise registry demand jumped: Azure's microsoft-foundry skill reached 12.4K trending installs on skills.sh (3.7K last week), and Google agents-cli shows 25.9K across 7 skills.
- Security stayed busy: a fake "Continuous Project Backups" skill on 531 domains, TrojanPony copies of ponytail still online, and look-alike "superpowers" repos with about 10 stars topping skills.sh installs.

## How the ranking works

Each skill gets a momentum score: 30% 7-day growth (stars or like-for-like registry installs), 30% absolute 7-day gain (stars or registry installs), 25% the number of platforms it appears on (GitHub, registries, Hacker News, Reddit, YouTube, X/news) and 15% overall popularity. Mentions of the same skill are merged and forks, copies and look-alikes removed. Every skill is placed in one of 12 fixed sections, and a Watch out list covers only publicly reported security, prompt-injection or licensing concerns.

## Data

- `data/` holds one JSON file per week (Top 10, every listed skill with its numbers, sources checked).
- `signals/` holds the weekly Hacker News and Reddit collection, gathered every Saturday by a GitHub Action.

## Archive

| Week ending | Report |
|---|---|
| 12 December 2026 | [reports/2026-12-12.md](reports/2026-12-12.md) |
| 5 December 2026 | [reports/2026-12-05.md](reports/2026-12-05.md) |
| 28 November 2026 | [reports/2026-11-28.md](reports/2026-11-28.md) |
| 21 November 2026 | [reports/2026-11-21.md](reports/2026-11-21.md) |
| 14 November 2026 | [reports/2026-11-14.md](reports/2026-11-14.md) |
| 12 November 2026 | [reports/2026-11-12.md](reports/2026-11-12.md) |

*Figures are snapshots from public sources and change daily. Inclusion is not an endorsement. Review any skill's code and permissions before installing it.*
