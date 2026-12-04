import os

ENTRY = (
    "$50,597 at 21:00 WIB, 5 Dec 2026. BTC flushed to $49,369 and sits "
    "at $49,923, still below the $50,019 low it broke; a 23.6% retrace "
    "of the $54,574-to-$49,369 leg lands at $50,597 as shorts cover "
    "into the reclaim. Wrong on an hourly close below $49,369."
)


def main() -> None:
    # 49,369 + 23.6% of (54,574 - 49,369) = 50,597.
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
