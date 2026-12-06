#!/usr/bin/env python3
"""Encode a memory image as a VP-701 Floating Point BASIC bootstrap tape.

The FP BASIC bootstrap (one page at 0000, loaded with the monitor's Tape
Read) has its own tape routines: key B reads 3F pages into 0100-3FFF, key F
writes them, key 1 starts BASIC at 1000. Its format differs from the
monitor's, so tools/vip-tape.py cannot make this tape.

Write routine (00CF): every bit is one cycle of Q, high then low, both halves
the same length: 0x0A delay loops for a 0, 0x20 for a 1 (about 250 and 630 us
with the call overhead; measured on MAME's fpbasic recording). A recording
is a leader of zeros (R9.1 = 0x40 at 00A1), then per byte a start 1, eight
data bits LSB first and a parity bit; data plus parity hold an even number
of 1s.

Read routine (0071): times the half-cycle where EF2 is asserted against a
fixed count (about 436 us), so either tape polarity reads.

Output is the .tap format rtl/vip_tape.sv plays: "VIP1", a little-endian
interval count, then 32-bit words, bit 31 = EF2 pin level, bits 30:0 =
microseconds.
"""

import argparse
from pathlib import Path
import struct
import sys


MAGIC = b"VIP1"
HALF_US = (250, 630)  # one half-cycle of a 0 and of a 1
LEADER_CYCLES = 0x4000
TRAILER_CYCLES = 64
IDLE_US = 500_000  # Q low before and after the recording


def encode(data):
    """Return the interval words for one recording of data."""
    words = [IDLE_US]

    def cycle(bit):
        words.append((1 << 31) | HALF_US[bit])
        words.append(HALF_US[bit])

    for _ in range(LEADER_CYCLES):
        cycle(0)
    for byte in data:
        bits = [(byte >> k) & 1 for k in range(8)]
        cycle(1)
        for bit in bits:
            cycle(bit)
        cycle(sum(bits) & 1)
    for _ in range(TRAILER_CYCLES):
        cycle(0)
    words.append(IDLE_US)
    return words


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("source", type=Path, help="memory image from 0000")
    parser.add_argument("output", type=Path, help="new .tap file")
    parser.add_argument("--start", type=lambda s: int(s, 16), default=0x100,
                        help="first address, hex (default 0100)")
    parser.add_argument("--end", type=lambda s: int(s, 16), default=0x4000,
                        help="end address, exclusive, hex (default 4000)")
    args = parser.parse_args()

    image = args.source.read_bytes()
    if not 0 <= args.start < args.end <= len(image):
        sys.exit(f"{args.source}: {len(image)} bytes, range"
                 f" {args.start:04X}-{args.end:04X} does not fit")
    words = encode(image[args.start:args.end])
    with args.output.open("xb") as out:
        out.write(MAGIC + struct.pack("<I", len(words)))
        out.write(struct.pack(f"<{len(words)}I", *words))
    seconds = sum(w & 0x7FFFFFFF for w in words) / 1e6
    print(f"{args.end - args.start} bytes, {len(words)} intervals,"
          f" {seconds:.1f} s")


if __name__ == "__main__":
    main()
