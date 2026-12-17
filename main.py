"""Save the burnt rice: lift the pale top, steam, fluff."""
from pathlib import Path

ENTRY = """1. Off heat, don't stir: spoon only pale top rice into a clean bowl, leaving dark grains behind.
2. Cover bowl with a damp towel 5 minutes; steam loosens grains without wetting them.
3. Fluff with a fork; if smoke lingers, add a pinch of salt or a few drops of lemon."""

assert 1 <= len(ENTRY) <= 280
assert ENTRY.count("\n") == 2

def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output"); out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY), "chars")

if __name__ == "__main__":
    main()
