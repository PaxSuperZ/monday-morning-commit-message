"""Write the Monday Morning Commit Message entry to /output/entry.txt."""

from pathlib import Path

ENTRY = "feat: survived monday morning by pretending my to-do list is a suggestion, not a contract"


def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
