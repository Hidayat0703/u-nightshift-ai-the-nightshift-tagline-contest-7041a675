from pathlib import Path

ENTRY = "Nightshift counts real x402 agent payments on-chain. Miss one? We correct the count publicly."


def write_entry(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


def main() -> None:
    try:
        write_entry(Path("/output"))
    except OSError:
        write_entry(Path(__file__).resolve().parent / "output")


if __name__ == "__main__":
    main()
