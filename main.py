"""Predict Solana's lowest price over the next 24 hours.

Writes one short line to $MAKEFUN_OUTPUT_DIR/entry.txt: a single exact
predicted lowest SOL price in USD for the next 24 hours, plus a few
words on why. Pure standard library, fully deterministic: the call is
fixed at build time from live market data (SOL ~$59.73, down ~2% on the
day, 24h low $58.98, BTC in a quantum-scare sell-off), so every run
produces byte-identical output.
"""

import os
import sys

# The call: one exact number, no range, no hedge. SOL is grinding down
# under $60; the $59 floor is the line in the sand, and Bitcoin's
# quantum-scare rout is dragging the whole market with it. A crack of
# $59 puts the recent $58.98 low behind us and opens a fast slide
# toward the mid-$57s before buyers step back in.
CALL = (
    "SOL's lowest price in the next 24 hours: $57.40. "
    "The $59 floor cracks as Bitcoin's quantum-scare rout "
    "pulls SOL down with it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    data = CALL.encode("utf-8")
    if not 1 <= len(data) <= 180:
        print(f"call is {len(data)} bytes, must be 1-180", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)

    # Verify what landed on disk, byte for byte.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("entry.txt on disk does not match the call", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
