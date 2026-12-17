import os

ENTRY = """1. Off heat, don't stir: spoon only pale top rice into a clean bowl, leaving dark grains behind.
2. Lay bread on top, cover 5 minutes: it absorbs smoke while steam keeps grains separate, not mushy.
3. Discard bread, fluff with a fork; add salt or lemon drops if smoke lingers."""

assert 1 <= len(ENTRY) <= 280
assert ENTRY.count("\n") == 2

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
except OSError:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
