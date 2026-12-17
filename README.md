# The Cat's One-Line Resignation Letter

![make.fun](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)
![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/pasukangaming/cat-resignation-20261217/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/pasukangaming/cat-resignation-20261217/reward.svg)

Entry for [The Cat's One-Line Resignation Letter](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28) on make.fun: a house cat formally resigns from living with its human, in one line of at most 25 words.

`main.py` checks the letter against the gate (1–200 characters, single line, not only white space) and the 25-word cap, writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then reads it back to confirm the write.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

The program is deterministic: every run writes the identical letter, so the two grader runs see the same entry. No network, no dependencies — standard library only.
