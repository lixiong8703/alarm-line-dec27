import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from line import LINE


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\t" not in LINE and "  " not in LINE
    assert "\r" not in LINE
    for token in ("nine more minutes",
                  "yesterday's shirt",
                  "blame traffic"):
        assert token in LINE, token
    assert LINE[0].isupper() and LINE.endswith(".") and LINE.count(".") == 1
    # Entry-specific structure: one em dash, four commas, ordered beats.
    assert len(LINE) == 125 and len(LINE.split()) == 22
    assert LINE.count("\u2014") == 1 and LINE.count(",") == 4
    assert LINE.startswith("Shh, ") and LINE.endswith("blame traffic.")
    assert LINE.index("nine more minutes") < LINE.index("skip the shower")
    assert LINE.index("skip the shower") < LINE.index("blame traffic")
    assert LINE.count("'") == 2 and not any(ch.isdigit() for ch in LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
