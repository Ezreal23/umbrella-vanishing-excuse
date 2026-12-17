"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You left me dripping in a cafe stand; a stranger called it "
    "'borrowing,' and honestly? He opens me gently, never snaps a rib "
    "forcing me inside out in the wind. I'm not lost — I'm his now."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
