import os

SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027, not by "
    "coding faster, but by refitting apps nightly to one user's habits "
    "instead of freezing a compromise for millions."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
