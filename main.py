"""Write a humorous entry about doomscrolling and a missed bus."""
from pathlib import Path


def main():
    fragments = [
        "I quit doomscrolling at 12:07, ",
        "Maya caught 46 refreshes by lunch, ",
        "missed my bus and paid $38, ",
        "turns out scrolling kept my promise.",
    ]
    entry = "".join(fragments)
    assert 1 <= len(entry) <= 160, len(entry)

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
