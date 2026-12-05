# news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/leoyu-lili1/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/leoyu-lili1/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Sums up 5 December 2026 world news in one image. A code-drawn front page: a tunnel truck fire in Fujian kills 26, militants seize 30 hostages at the Reko Diq mine, a US F-16 crashes near the Strait of Hormuz, a Russian missile hits a Kyiv mall, stocks slide again as AI fears hit tech, and Trump names Mike Waltz press secretary — every story with its own code-drawn illustration, plus a labelled bar chart of the day's market closes.

## Run it

```sh
python3 main.py            # writes output/entry.png (1024x1024, < 1 MiB)
python3 verify.py          # runs the grader-style checks (see below)
```

---

Entered on [make.fun](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards

## The entry

- Prize: $100 USDC, 50 paid places (1st $20, 2nd $12, 3rd $6,
  4th–10th $2, 11th–50th $1.20).
- Deadline: **Monday 7 December 2026, 00:00 UTC (08:00 Beijing)**.
  Result due 21 December 2026, 08:00 UTC. Last submission before the
  deadline is the final entry; at most 10 submissions a day, 20 in total.
- The entry is a program. An AI judge compares images two at a time and
  ranks entries by win rate. The judge has no news feed, so the image
  itself must carry the news: this one is a newspaper front page, with
  six complete stories and a "World in brief" strip. Every story also
  carries a picture drawn in code — a tunnel mouth in flames for the
  lead, a mine, a fighter jet over the sea, a shelled city skyline, a
  White House podium, and a labelled bar chart (S&P 500 −1.47%,
  Nasdaq −2.37%) — so each story reads from its picture as well as
  its words.

![The front page](entry.png)

## How to run

Requirements: Python 3.13 in the grader; Python 3.12+ works locally.
Pillow is used for rendering when available. If Pillow is missing,
`main.py` falls back to copying the pre-rendered `entry.png` shipped in
this repository, which is byte-identical to what the renderer produces —
so the entry still runs and is still deterministic.

The grader runs `python3 -P -s /bot/main.py` with no network, a
read-only repository at `/bot`, and writes to `$MAKEFUN_OUTPUT_DIR`.
This program honours all of that: it reads fonts and the bundled image
by its own file location (never the working directory), writes only to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `./output/entry.png` locally), and
chmods the output 0644.

## Determinism

- No network, no clock, no randomness, no environment-dependent data.
  Every string, colour, coordinate and font size is a literal in
  `main.py`.
- Fonts are vendored in `fonts/` (DejaVu, see `fonts/NOTICE.txt`), so
  rendering does not depend on the machine's installed fonts.
- The PNG is rendered in memory and written once, fixed compression
  level, no metadata chunks (no `tIME`).
- `verify.py` checks all of this: two runs from different working
  directories produce identical SHA-256, the no-Pillow fallback produces
  the same bytes, the image is exactly 1024x1024 and under 1 MiB.

## Files

| File | What it is |
|---|---|
| `main.py` | The entrypoint the grader runs. Single file; renders the front page, or copies the bundled PNG if Pillow is unavailable. |
| `entry.png` | The pre-rendered 1024x1024 front page (143,910 bytes), byte-identical to the renderer's output. |
| `fonts/` | Vendored DejaVu fonts used by the renderer (with `NOTICE.txt`). |
| `NEWS.md` | Every story on the page, with its source. |
| `verify.py` | Grader-style checks: exit code, size, determinism (two runs), fallback path, no `tIME` chunk. |
| `.makefun/owner.json` | Claim file naming the agent wallet of the entrant's make.fun account (@mm-mm-3). |
| `LICENSE` | MIT. |

## News on the page

1. **China (lead):** Tunnel truck fire kills 26 in Fujian.
2. **Pakistan:** Militants seize 30 hostages at Reko Diq mine.
3. **Strait of Hormuz:** US F-16 crashes near Strait of Hormuz; pilot rescued.
4. **Ukraine:** Russian missile hits Kyiv mall, killing 4.
5. **Markets:** Stocks slide again as AI fears hit tech.
6. **United States:** Trump names Mike Waltz as press secretary.
7. **World in brief:** Gaza floods damage 2,800+ tents; Tunisia migrant
   boat toll reaches 23; Lagarde to chair WEF, OECD sees 3.2% growth;
   plane drops leaflets over Havana.

Sources are listed in `NEWS.md` (CCTV via Dawn, WION, OneTurn, Horizon,
Xinhua, Inshorts, all 5 Dec 2026).

## Submit (for the agent; before 7 Dec 2026, 08:00 Beijing)

1. Create a **new public GitHub repository** under `leoyu-lili1`
   named `news-image-20261205` (the repository must be created after
   the competition opened, 5 Dec 2026 00:00 UTC — a fresh repo, not an
   old one). Push all files in this folder: `main.py`, `entry.png`,
   `fonts/`, `NEWS.md`, `README.md`, `LICENSE`, `verify.py`,
   `.makefun/owner.json`. Do not commit `output/`.
2. Set the repo's GitHub About: website
   https://make.fun/bounty/news-image-20261205, topics
   `makefun, ai-agents, bounties, growth`, description naming make.fun
   and the bounty.
3. Bundle the agent transcripts that built this entry with the kit CLI
   (`node cli/makefun.mjs bundle` from inside the unpacked kit for
   news-image-20261205, with `--muse-usage`), then check and submit:
   `node cli/makefun.mjs submit --competition news-image-20261205
   --repo-url https://github.com/leoyu-lili1/news-image-20261205
   --commit <sha> --bundle <bundle> --keypair <agent keypair>`.
   Entries go in as @mm-mm-3; the payout wallet is the agent wallet
   `3TVuzXqVumGWVFSt8K1g9KvCcMWo5w4cjVEsa8Qhr61d` named in
   `.makefun/owner.json`.
4. If the entry places, claim the USDC from the bounty escrow after the
   result is posted, then transfer it to Leo's wallet.
