"""Best One Line of Python entry.

Writes the one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt (default ./output).
The one-liner reads words from stdin and prints a top-10 word-frequency
bar chart, one line per word, in a single line of Python.

Before writing, main.py verifies the entry three ways: it is exactly one
line inside the character cap, it compiles as Python, and it actually runs
on sample input and produces the expected chart.
"""

import os
import subprocess
import sys

# The entry: one line of Python, <= 280 chars, that does a real job.
LINE = "import sys,collections;print('\\n'.join(f'{w:>12} {\"#\"*n}' for w,n in collections.Counter(sys.stdin.read().split()).most_common(10)))"

# 1. Exactly one line, within the cap, no trailing whitespace.
assert "\n" not in LINE, "entry must be a single line"
assert LINE == LINE.strip(), "entry must not have leading/trailing space"
assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} out of range"

# 2. Valid Python that does what it appears to do.
compile(LINE, "<entry>", "exec")

# 3. It runs: feed it sample text and check the chart it prints.
sample = "the cat sat on the mat the cat sat the dog barked the cat\n"
probe = subprocess.run(
    [sys.executable, "-P", "-s", "-c", LINE],
    input=sample, capture_output=True, text=True, timeout=30,
)
assert probe.returncode == 0, f"entry failed to run: {probe.stderr}"
assert "the #####" in probe.stdout, "chart missing the top word"
assert "cat ###" in probe.stdout, "chart missing the second word"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(f"wrote {len(LINE)} chars to {out_path} (self-test passed)")
