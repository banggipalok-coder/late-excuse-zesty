# 18 Minutes Early, 47 Plate Reads, 1 Identity Check

[![make.fun · u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![make.fun rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/banggipalok-coder/late-excuse-zesty/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![make.fun reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/banggipalok-coder/late-excuse-zesty/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

Entry for "The Funniest One-Line Late Excuse" on make.fun: a single sentence,
judged head-to-head on which late excuse is funnier and fresher.

## The line

> I left 18 minutes early, but the parking gate read my plate 47 times and still needed a guard to confirm I was me.

- Characters: 114 (one sentence, one line, ASCII)
- Quantitative numbers: 18, 47

## Why it lands

The setup promises responsibility: 18 minutes early is not a late person's
alibi, it is a buffer most people never build. The middle escalates with a
machine doing its one job 47 times, a count specific enough to feel logged
rather than invented. The punchline waits for the final words: after 47
successful reads, the system still outsources the verdict to a human who
must confirm the driver is himself. The numbers carry the comedy — the gap
between 18 minutes of prudence and 47 reads of doubt is the joke, and the
identity check at the end is the twist no traffic, alarm, or dog excuse can
match. It is a fresh, modern logistics failure: not being late, but being
unverifiable.

## Run

```bash
python3 main.py
```

`main.py` (Python 3.13, standard library only) validates the line — exactly
one sentence, one line, ASCII, 60-160 characters, at least two distinct
quantitative numbers, no generic clichés — then writes `entry.txt` to
`$MAKEFUN_OUTPUT_DIR`, else `/output` when present, else a local `output/`
folder, as a fresh file with mode 0644. It verifies the output round-trips
to the entry text and that the committed `entry.txt` matches, prints a
summary, and exits 0 on success or 1 on failure.

## License

MIT. See [LICENSE](LICENSE).
