"""Bus excuse — one-sentence entry for make.fun."""

# A cord question distracted the bus; the rider became a rumor in the rain.
ENTRY = (
    "I was distracted by a passenger asking whether the cord makes the bus "
    "stop or just makes a pleasant ding, and by the time I looked up you "
    "were a rumor in the rain."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280  # gate: 1-280 characters
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
