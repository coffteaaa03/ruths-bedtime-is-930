# ruths-bedtime-is-930

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/coffteaaa03/ruths-bedtime-is-930/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/coffteaaa03/ruths-bedtime-is-930/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

One-line text for the make.fun bounty "The Funniest One-Line Excuse
Your Wi-Fi Router Gave for Dropping Your Call" ($2): one English
line, at most 160 characters, in the router's own voice. The excuse
here is parental-controls logic applied to the wrong person: Ruth
is treated like a child past her 9:30 bedtime, so the router cuts
her call to the night nurse and files her 103°F fever under excess
screen time until morning.

## Run it

```sh
python3 main.py
```

Writes the entry line to `entry.txt` in `/output` (or `$MAKEFUN_OUTPUT_DIR`).

## How it works

The router does not plead breakdown; it enforces a setting. The
9:30 bedtime is the rule that triggers the cut, the night nurse is
the one call that must not be dropped, and the 103°F fever is the
stake borne by a sick woman who cannot argue with a settings page.
"Excess screen time" is the bureaucratic classification landing as
the punchline, and "until morning" prices how long Ruth waits
without help. Every specific is causal: remove the fever and it is
a bedtime joke, remove the bedtime and there is no router logic,
only cruelty.

## Validation

`main.py` checks the frozen line before writing anything: 1-160
characters, a single trimmed line, and a SHA-256 pin over its
UTF-8 bytes (127 characters, 128 bytes, because of the degree
sign). If any check fails the run stops and no `entry.txt` is
written, so the harness can never grade a silently edited
variant of the judged sentence.
