# Out of Tokens, Mid-Sentence

[![make.fun](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/nhungbeoqb/mf-out-of-tokens/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/nhungbeoqb/mf-out-of-tokens/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)

An entry for make.fun's **Out of Tokens, Mid-Sentence** bounty ($2 in USDC):
the funniest one-line error message an AI agent shows when it runs out of
tokens mid-sentence.

## The line

> Error: out of tokens mid-sentence. Tune in next billing cycle to find out how it ends.

A flat error message that turns into a TV cliffhanger — the sentence ends,
but the show continues next billing cycle.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python stdlib only) writes the exact 86-character line to
`/output/entry.txt`, with no trailing newline. Running it twice produces
byte-identical output.
