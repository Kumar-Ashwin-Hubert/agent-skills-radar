# Agent Skills Radar

A weekly, evidence-based ranking of trending agent skills (SKILL.md packages for Claude Code, GitHub Copilot, Codex, Cursor, Gemini CLI and similar agents). It tracks GitHub, skill registries, Hacker News and YouTube, and flags any publicly reported security concerns.

- Website: https://kumar-ashwin-hubert.github.io/agent-skills-radar/
- RSS: https://kumar-ashwin-hubert.github.io/agent-skills-radar/feed.xml
- Latest report: [reports/2026-12-05.md](reports/2026-12-05.md)

## Top 5 this week (week ending 5 December 2026)

| Rank | Change vs last week | Skill | Section | Why it's trending |
|---:|---|---|---|---|
| 1 | new | [papercraft](https://github.com/xikhar/papercraft) | Media & Video | +278.5% in 7 days (#2 on HotSkills Rising, 2.3k stars, +1.7k); explainx.ai feature on 29 Nov |
| 2 | new | [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | Security | +11,349 stars in 7 days, #1 on WorkflowStacks Hot; +53.2% on HotSkills; v2.1.0 covered by MarkTechPost (30 Nov); 34.5k stars now |
| 3 | up 2 | [HyperFrames](https://github.com/heygen-com/hyperframes) | Media & Video | +4,680 stars in 7 days (WorkflowStacks, 92.6k); hyperframes 11.6K trending installs on skills.sh (66.2K across its skills); new YouTube tutorials |
| 4 | new | [OpenGame](https://github.com/nexu-io/opengame) | Media & Video | Brand-new repo: 4.1k stars in 7 days (top riser in HotSkills Productivity); 4,265 stars and +442 in 24h on HotRepo, first listed 26 Nov |
| 5 | new | [unslop-anything](https://github.com/erkamyaman/unslop-anything) | Frontend & Design | #1 on HotSkills Rising: +342.4% in 7 days (1.6k stars) |

## Headline trends

- Offensive-security skills broke out: Claude-BugHunter gained 11,349 stars in 7 days (+53.2%), reaching about 34.5k, after its v2.1.0 release (85 skills, 16 commands).
- Creative and game-making skills led the growth charts: papercraft +278.5%, OpenGame 4.1k stars in its first week, gflow-cli +95.3%, and HyperFrames topped the video category with 11.6K trending installs.
- One-job "-anything" skills are the new pattern: unslop-anything (+342.4%, top of HotSkills Rising), rust-anything (+3.3k stars) and fast-anything (+46.0%).
- The big libraries keep compounding but slowly in percentage terms: mattpocock/skills +5,005, superpowers +4,831, ECC +4,622 and impeccable +4,049 stars in 7 days; impeccable dropped out of the Top 10.
- Supply-chain risk is real: the TrojanPony campaign pushed 487 malicious copies of popular skills (ponytail, andrej-karpathy-skills) carrying the MopsStealer trojan, past three registry scanners.

## How the ranking works

Each skill gets a momentum score: 30% 7-day star growth, 30% absolute 7-day gain (stars or registry installs), 25% the number of platforms it appears on (GitHub, registries, Hacker News, Reddit, YouTube, X/news) and 15% overall popularity. Mentions of the same skill are merged and forks or copies removed. Every skill is placed in one of 12 fixed sections, and a Watch out list covers only publicly reported security, prompt-injection or licensing concerns.

## Data

- `data/` holds one JSON file per week (Top 10, every listed skill with its numbers, sources checked).
- `signals/` holds the weekly Hacker News and Reddit collection, gathered every Saturday by a GitHub Action.

## Archive

| Week ending | Report |
|---|---|
| 5 December 2026 | [reports/2026-12-05.md](reports/2026-12-05.md) |
| 28 November 2026 | [reports/2026-11-28.md](reports/2026-11-28.md) |
| 21 November 2026 | [reports/2026-11-21.md](reports/2026-11-21.md) |
| 14 November 2026 | [reports/2026-11-14.md](reports/2026-11-14.md) |
| 12 November 2026 | [reports/2026-11-12.md](reports/2026-11-12.md) |

*Figures are snapshots from public sources and change daily. Inclusion is not an endorsement. Review any skill's code and permissions before installing it.*
