from pathlib import Path

ENTRY = "Butter two thick slices of sourdough, stack sharp cheddar and a smear of Dijon, then griddle low and slow until the crust crackles gold and the cheese pulls in long strands."


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
