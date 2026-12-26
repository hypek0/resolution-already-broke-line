"""Write a New Year's resolution confession about befriending Gus the pigeon."""
from pathlib import Path


def main():
    fragments = [
        "I quit pastries at 12:01, ",
        "met Gus the pigeon at 12:05, ",
        "fed him 3 rolls and spent $9, ",
        "but leaving now would be abandonment.",
    ]
    entry = "".join(fragments)
    assert 1 <= len(entry) <= 160, len(entry)

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
