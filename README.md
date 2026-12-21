# Agent Skills Radar

A weekly, evidence-based ranking of trending agent skills (SKILL.md packages for Claude Code, GitHub Copilot, Codex, Cursor, Gemini CLI and similar agents). It tracks GitHub, skill registries, Hacker News, Reddit, YouTube and X, ranks skills by momentum rather than opinion, and flags any publicly reported security concerns.

- Website: https://kumar-ashwin-hubert.github.io/agent-skills-radar/
- RSS: https://kumar-ashwin-hubert.github.io/agent-skills-radar/feed.xml
- ⭐ My Picks (my personal catalogue of skills and agents): [catalogue/README.md](catalogue/README.md)
- Latest report: [reports/2026-12-19.md](reports/2026-12-19.md)

## Top 5 this week (week ending 19 December 2026)

| Rank | Change vs last week | Skill | Section | Why it's trending |
|---:|---|---|---|---|
| 1 | new | [popost](https://github.com/PopostAI/popost) | Media & Video | +4.2k stars in 7 days (HotSkills Hottest, 18 Dec); 4,937 now; new at #8 on the aiagents.org.uk chart (+3,089) |
| 2 | new | [explainer-video](https://github.com/doorlessai/explainer-video) | Media & Video | +3.3k stars in 7 days (HotSkills Rising, 18 Dec); 3,662 now; new at #15 on the aiagents.org.uk chart (+2,704) |
| 3 | up 4 | [HyperFrames](https://github.com/heygen-com/hyperframes) | Media & Video | +11,413 stars since last week's report (+11.6%); 110,201 now; #1 on the aiagents.org.uk chart; 9.6K trending installs on skills.sh |
| 4 | new | [youtube-research-skills](https://github.com/TubeLabHQ/youtube-research-skills) | Research | +1k stars in 7 days (HotSkills Rising, 18 Dec); 1,571 now |
| 5 | new | [Matt Pocock skills](https://github.com/mattpocock/skills) | Coding & Engineering | +7,042 stars since last week's report (+2.0%); 352,155 now; grilling 5.6K trending installs on skills.sh |

## Headline trends

- Video took over the chart: HyperFrames added 11,413 stars since last week's report (110,201 now) and topped the aiagents.org.uk weekly chart, while popost (+4.2k) and explainer-video (+3.3k) were HotSkills' hottest and fastest-rising skills.
- The big engineering packs kept compounding at 1–3% a week: Matt Pocock's skills +7,042 stars, ponytail +6,557 and superpowers +3,999, each with skills.sh installs behind them.
- Last week's breakouts cooled: icm-architect slowed to +2,126 stars (from +5,300), and eight of last week's Top 10, including its top six, dropped out.
- Registry demand eased: Azure's microsoft-foundry skill fell to 4.8K trending installs on skills.sh (12.4K last week) and Google agents-cli to 7.7K across its skills (25.9K), while microsoft/playwright-cli rose to 1.3K (883).
- All five brand-new repos worth noting are media skills (opentv, nb3-pixel-character-craft, GPT-code-video-skills, blender-anything, reav); security write-ups again covered the fake 'Continuous Project Backups' skill and sponsor-steering instructions in explainer-video.

## How the ranking works

Each skill gets a momentum score: 30% 7-day growth (stars or like-for-like registry installs), 30% absolute 7-day gain (stars or registry installs), 25% the number of platforms it appears on (GitHub, registries, Hacker News, Reddit, YouTube, X/news) and 15% overall popularity. Mentions of the same skill are merged and forks, copies and look-alikes removed. Every skill is placed in one of 12 fixed sections, and a Watch out list covers only publicly reported security, prompt-injection or licensing concerns.

## Data

- `data/` holds one JSON file per week (Top 10, every listed skill with its numbers, sources checked).
- `signals/` holds the weekly Hacker News and Reddit collection, gathered every Saturday by a GitHub Action.

## Archive

| Week ending | Report |
|---|---|
| 19 December 2026 | [reports/2026-12-19.md](reports/2026-12-19.md) |
| 12 December 2026 | [reports/2026-12-12.md](reports/2026-12-12.md) |
| 5 December 2026 | [reports/2026-12-05.md](reports/2026-12-05.md) |
| 28 November 2026 | [reports/2026-11-28.md](reports/2026-11-28.md) |
| 21 November 2026 | [reports/2026-11-21.md](reports/2026-11-21.md) |
| 14 November 2026 | [reports/2026-11-14.md](reports/2026-11-14.md) |
| 12 November 2026 | [reports/2026-11-12.md](reports/2026-11-12.md) |

*Figures are snapshots from public sources and change daily. Inclusion is not an endorsement. Review any skill's code and permissions before installing it.*
