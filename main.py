from pathlib import Path


def main() -> None:
    sentence = (
        "Next week, 10,000 AI agents will buy the same Bitcoin dip in one millisecond, "
        "then each publish a thread titled 'Why I Bet Against the Herd'."
    )
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_bytes(sentence.encode("utf-8"))


if __name__ == "__main__":
    main()
