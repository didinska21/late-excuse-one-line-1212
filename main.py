from pathlib import Path


ENTRY = "The crossing guard made me try again. She asked a boy eating his mitten to show me how."


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
