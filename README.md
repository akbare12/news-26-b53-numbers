# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b53-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b53-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**:
50 stories across 10 regions, in a dark navy broadsheet (layout V51 — the
loop's first dark-theme entry).

## The day in three stories

1. **Macy's 100th Thanksgiving Parade postponed by storm [C]** — the first
   weather delay in the parade's history; 60 mph gusts grounded the
   balloons and the parade moved to Saturday 28 Nov, 08:30 ET.
2. **IRGC claims two tankers hit by mines in the Strait of Hormuz [CL]** —
   a supertanker carrying over 2 million barrels said ablaze near Khasab;
   Brent rose to $93.8 a barrel.
3. **Markets rebound as the Trump tariff salvo softens [C]** — the US plan
   for 14 partners spares existing July duties; STOXX +1.6%, China facing
   the top rate of 20%.

Below the heroes: 10 numbered city cards (Gaza, Kyiv, Bogor, Jerusalem,
Pyongyang, Washington, London, Moscow, Bangkok, Cologne), a world map with
12 story pins, 37 more briefs, a timeline and a date check that names the
events deliberately excluded because they happened on other days.

## How it is built

- `gen.py` (Pillow, build time only) renders `entry.png` at 1024×1024.
  Every string is measured with PIL font metrics — no truncation anywhere —
  and the render asserts its own layout: WHY IT MATTERS ends with a period
  and clears the stat bar by ≥ 6 px, card decks clear their stat strips by
  ≥ 3 px, map label boxes are pairwise disjoint with dot circles ≥ 9 px
  away and dots ≥ 18 px apart, and a duplicate scan flags any ALSO item
  sharing ≥ 3 distinctive words with a hero, a card or another ALSO item.
- `main.py` is standard-library only: it copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR/entry.png` and verifies the copy byte for byte.
  It never runs `gen.py` and never touches the network.

## Verification

- entry.png sha256: `47b1d293fac8aaa27596fbf010b3bd3787288fbf019f47dc77eaa79b8f1baa32`
- entry.png size: 187126 bytes (1024×1024, under the 1 MiB cap)
- Stories: 50 (3 heroes + 10 cards + 37 ALSO)
- Layout asserts passed at render: 10770
- Masthead fix (reviser): divider moved below the date text (date y=42,
  divider y=60, DATE CHECK band 62–90) — 7 new asserts prove the date
  bbox clears the divider by ≥ 2 px and both DATE CHECK lines fit above
  hero top y=92; verified by 4x masthead crop + pixel scan.
- Stdlib-venv simulation: PASS (see build log; main.py exit 0, output sha matches)
- Tags: `[C]` confirmed, `[R]` reported, `[CL]` claim / 25 Nov event — see the
  footer legend on the image itself.

## License

MIT — see `LICENSE`.
