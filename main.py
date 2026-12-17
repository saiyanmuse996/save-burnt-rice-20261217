import os

ENTRY = """1. Off heat, don't stir: spoon only pale top rice into a clean bowl, leaving dark grains behind.
2. Cover bowl with a damp towel 5 minutes; steam loosens grains without wetting them.
3. Fluff with a fork; if smoke lingers, add a pinch of salt or a few drops of lemon."""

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
