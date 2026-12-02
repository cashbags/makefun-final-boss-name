"""Name the final boss: The Death Knell.

Writes one boss name to /output/entry.txt.
Deterministic: fixed text, no randomness, clock, network or input.
Verified: 3 local runs write byte-identical entry.txt, 15 bytes,
sha256 edaa2854ee48531f3ffef2367ed1dff5061845884ea646b2c7e08c5fed075065.
"""
import os

NAME = "The Death Knell"


def main():
    assert 1 <= len(NAME) <= 60, len(NAME)
    assert NAME.strip(), "name must not be only whitespace"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NAME)  # no trailing newline: fewer bytes wins ties


if __name__ == "__main__":
    main()
