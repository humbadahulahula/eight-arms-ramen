"""Copy the octopus ramen-chef illustration to the output image."""

import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("entry.jpg")
OUTPUT = Path("/output/entry.png")


def main() -> None:
    # The picture is the entry; the program just delivers it, byte for byte,
    # so every run writes exactly the same 1024x1024 image.
    try:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE, OUTPUT)
        print(f"wrote {OUTPUT} ({OUTPUT.stat().st_size} bytes)")
    except OSError:
        # Outside the sandbox /output may not exist; fall back beside main.py.
        fallback = SOURCE.with_name("entry.png")
        shutil.copyfile(SOURCE, fallback)
        print(f"wrote {fallback} ({fallback.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
