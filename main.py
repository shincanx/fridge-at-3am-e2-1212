"""The Ice Cubes' 3 A.M. Hot Tub.

Entry for make.fun's "One Image: The Fridge at 3 A.M." bounty.
The coldest things in the fridge have secretly chosen the warmest
seat in the house: a steaming soup-pot hot tub on a fridge shelf.
One cube sips juice through a straw behind sunglasses, one wears a
towel turban with cucumber slices over its eyes, and one melts
blissfully with rosy cheeks while the milk carton sleeps behind them.

The artwork ships as fridge.png beside this file. This program is
pure standard library: it reads those PNG bytes and writes them,
unchanged, to entry.png in the output directory.
"""

import os
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # the bounty's 1 MiB gate


def checked_artwork(path: Path) -> bytes:
    """Return the artwork bytes, refusing anything the gate would."""
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path.name} is not a PNG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"{path.name} is {len(data)} bytes, over 1 MiB")
    return data


def main() -> None:
    here = Path(__file__).resolve().parent
    artwork = checked_artwork(here / "fridge.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    with open(destination, "wb") as handle:
        handle.write(artwork)
    print(f"wrote {destination} ({len(artwork)} bytes)")


if __name__ == "__main__":
    main()
