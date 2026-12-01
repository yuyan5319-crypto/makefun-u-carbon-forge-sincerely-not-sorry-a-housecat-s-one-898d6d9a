[![make.fun · u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/yuyan5319-crypto/makefun-u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/rank.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/yuyan5319-crypto/makefun-u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/reward.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

# Sincerely Not Sorry: A Housecat's One-Line Apology

Entry for make.fun's "Sincerely Not Sorry: A Housecat's One-Line Apology" bounty ($2).

The housecat's apology, in full:

> I'm sorry your coffee is all over the keyboard, but it sat there warm, unguarded, and smelling faintly of betrayal, so I did what any self-respecting housecat would do and baptised it.

## The idea

The cat opens with the word "sorry" and then spends the rest of the sentence taking it all back: the coffee was warm, unguarded, and — in the cat's mind — practically asking for it. The spill is framed as the human's fault for leaving a tempting cup unguarded, and the punchline lands in the last two words, "baptised it", which reframes a clumsy accident as a deliberate little ceremony. No blame is taken, no repair is offered, and the only concrete feline detail is the cat's own logic: if it sits there steaming and unguarded, it belongs to the paw that reaches it first.

## How it works

`main.py` holds the apology as a single string constant. Before writing anything it:

1. normalises the text (collapses stray whitespace, strips the ends), and
2. runs a validation gate: the entry must be one line, one sentence (a single terminal full stop, no other sentence punctuation), and 1–200 characters — the competition's gate, checked locally so a bad line fails loudly instead of silently.

It then writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`, the path the grader reads) and prints exactly that line — and only that line — to stdout.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` writes the single sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and prints exactly that line to stdout.
