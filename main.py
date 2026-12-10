"""Sauvage at Home: one DIY recipe entry writer.

Contract: writes a single fixed DIY cologne recipe to /output/entry.txt.
The recipe is exactly 669 characters, inside the kit gate of 1-1000
UTF-8 characters, and it is written with no trailing newline.

Output-path precedence, in order:
  1. MAKEFUN_OUTPUT_DIR env var -> <dir>/entry.txt
  2. OUTPUT_PATH env var, used verbatim
  3. argv path (argv[1] or argv[2]): a directory -> <dir>/entry.txt,
     a file -> used directly; the script's own path is skipped
  4. default /output/entry.txt

Deterministic, stdlib only, no clock, randomness or network. The
writer refuses to overwrite the script itself or an existing
directory, and creates the output directory when it is missing.
"""

import os
import sys

ENTRY = "DIY Sauvage-style cologne. Top: 12 drops Calabrian bergamot, 4 drops Sichuan pepper. Heart: 10 drops lavender, 6 drops star anise. Base: 8 drops ambroxan, 10 drops vanilla absolute. Mix the oils in a 30 ml amber glass bottle, then add 20 ml perfumer's alcohol (95%). Macerate 4 weeks in a cool dark place, shaking gently twice a week. Dilute to 20% concentration: the oils already sit in alcohol, so no further dilution is needed; if a lighter scent is wanted, add 5 ml alcohol. Strain through a coffee filter, bottle and label. Safety: patch-test on skin first; keep alcohol away from flame; mix in a ventilated room; store the bottle upright away from heat and light."


def resolve_output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    out_path = os.environ.get("OUTPUT_PATH")
    if out_path:
        return out_path
    script = os.path.realpath(__file__)
    for arg in sys.argv[1:]:
        if not arg or arg.startswith("-"):
            continue
        if os.path.realpath(arg) == script:
            continue
        if os.path.isdir(arg):
            return os.path.join(arg, "entry.txt")
        return arg
    return os.path.join("/output", "entry.txt")


def main():
    path = resolve_output_path()
    if os.path.realpath(path) == os.path.realpath(__file__):
        raise SystemExit("refusing to overwrite the script itself")
    if os.path.isdir(path):
        raise SystemExit("output path is a directory")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    if os.path.getsize(path) != len(data):
        raise SystemExit("output write incomplete")


if __name__ == "__main__":
    main()
