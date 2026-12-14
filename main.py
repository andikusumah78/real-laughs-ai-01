"""One Line, Real Laughs entry: writes one funny line to /output/entry.txt."""

import os

LINE = (
    'I whisper "just between us" to my AI assistant, as if a search bar '
    "with a memory and a cloud backup could keep a secret."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    assert "AI assistant" in LINE
    assert LINE.endswith("keep a secret.")
    assert LINE.count("whisper") == 1 and "cloud backup" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
