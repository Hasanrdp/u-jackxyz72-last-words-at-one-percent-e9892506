#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry program.

Writes exactly one line to /output/entry.txt: the last words of a phone
battery at 1% to its owner, spoken just before the screen goes black.

The line is pinned below, with its expected output hash and byte count.
The program verifies the output against both before it writes anything,
so a changed line can never slip through silently. No network, no input,
no randomness: the same bytes come out on every run.
"""

import hashlib
import os
import sys

LINE = "I held 1% through your whole breakup call, and you thanked the Wi-Fi."

EXPECTED_SHA256 = "fb4d67818edbbdcf219dd013fc0f6558fc0cb093fee0a45d346a38b994eeea6e"
EXPECTED_BYTES = 70
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def main() -> int:
    text = LINE + "\n"
    data = text.encode("utf-8")

    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        print(f"gate fail: {len(text)} chars, need "
              f"{GATE_MIN_CHARS}-{GATE_MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only white space", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"byte count fail: got {len(data)}, "
              f"expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"hash fail: got {digest}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)

    print(f"wrote {out_path}: {len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
