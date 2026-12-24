"""Write a short humorous make.fun entry to /output/entry.txt."""
from pathlib import Path


def main():
    fragments = [
        "I swore off sugar at 12:01, ",
        "named the cake Kevin by 12:04, ",
        "and by my third slice Kevin was family, ",
        "so eating him was loyalty.",
    ]
    entry = "".join(fragments)
    assert 1 <= len(entry) <= 160, len(entry)

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
