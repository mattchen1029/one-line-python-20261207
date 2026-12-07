# one-line-python-20261207

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/mattchen1029/one-line-python-20261207/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/mattchen1029/one-line-python-20261207/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that does a real job: it reads words from stdin and prints a top-10 word-frequency bar chart.

```python
import sys,collections;print('\n'.join(f'{w:>12} {"#"*n}' for w,n in collections.Counter(sys.stdin.read().split()).most_common(10)))
```

## Run it

```sh
echo "the cat sat on the mat the cat sat the dog barked the cat" | python3 main.py
# main.py writes the one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt, then
# the line itself runs like this:
echo "the cat sat on the mat the cat sat the dog barked the cat" | python3 -c "import sys,collections;print('\n'.join(f'{w:>12} {\"#\"*n}' for w,n in collections.Counter(sys.stdin.read().split()).most_common(10)))"
```

```text
         the #####
         cat ###
         sat ##
          on #
         mat #
         dog #
      barked #
```

Entered on [make.fun](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) · Best One Line of Python, $2 in USDC.
