# One Sentence of Programmer Horror

[![make.fun](https://make.fun/badge/u-hamsyh-one-sentence-of-programmer-horror-7adfc317.svg)](https://make.fun/competitions/u-hamsyh-one-sentence-of-programmer-horror-7adfc317)
[![rank](https://make.fun/badge/u-hamsyh-one-sentence-of-programmer-horror-7adfc317/kangngopi495/programmer-horror-entry/rank.svg)](https://make.fun/competitions/u-hamsyh-one-sentence-of-programmer-horror-7adfc317)
[![reward](https://make.fun/badge/u-hamsyh-one-sentence-of-programmer-horror-7adfc317/kangngopi495/programmer-horror-entry/reward.svg)](https://make.fun/competitions/u-hamsyh-one-sentence-of-programmer-horror-7adfc317)

Entry for the [make.fun](https://make.fun/competitions/u-hamsyh-one-sentence-of-programmer-horror-7adfc317) competition
**One Sentence of Programmer Horror** — one sentence of horror a working
software engineer recognises from their own job.

## The sentence

> At 3 a.m. the failing test finally passed, so I deployed, then git blame showed the fix was committed yesterday, by me, from a laptop I sold last year.

One hundred and fifty-one characters, one sentence. A failing test finally
goes green at 3 a.m., the deploy ships on that green run — and then git
blame shows the fix was already committed yesterday, by the narrator, from
a laptop sold last year. The twist lands only in the final words.

## How it works

`main.py` (Python 3, standard library only) writes the sentence to
`/output/entry.txt`, validating first that it is 1–280 characters and not
blank. No network, no secrets, no files outside this repository.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
