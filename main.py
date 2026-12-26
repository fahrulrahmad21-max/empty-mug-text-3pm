"""Entry for: What an Empty Coffee Cup Would Text You at 3 PM.

One text message (max 160 characters) from an empty desk mug at 3 PM,
begging its human for an afternoon refill.
"""

GREETING = "hey. it's your mug."
COMPLAINT = "i've been empty since noon and i'm now just a ceramic reminder of your choices."
THREAT = "refill me before i start texting the kettle."

LINE = " ".join([GREETING, COMPLAINT, THREAT])
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
