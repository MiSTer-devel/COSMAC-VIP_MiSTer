#!/usr/bin/env python3
"""Write a COSMAC VIP printer test program as a .bin for Load Binary.

The program sends a banner, every printable ASCII character (0x20-0x7E) in
lines of 32, and "END OF TEST" through the VIPER P-1 / PR-40 printer port,
then loops in place. Each character is written with OUT 3, strobed with Q
high then low, and followed by a wait while EF3 reports busy, the handshake
published printer software uses. The run takes well under a second and
shows nothing on screen; the result is the captured printer output.

Code at 0000, text at 0013, zero-terminated (the port ignores a zero):

    0000  F8 00 BA    LDI 00, PHI RA      RA = text pointer
    0003  F8 13 AA    LDI 13, PLO RA
    0006  EA          SEX RA              OUT 3 sends M(RA), RA++
    0007  0A          loop: LDN RA
    0008  32 11       BZ done
    000A  63          OUT 3
    000B  7B 7A       SEQ, REQ            strobe
    000D  36 0D       B3 000D             wait while busy
    000F  30 07       BR loop
    0011  30 11       done: BR done
"""

import argparse

TEXT_ADDR = 0x13

CODE = bytes([
    0xF8, 0x00, 0xBA,
    0xF8, TEXT_ADDR, 0xAA,
    0xEA,
    0x0A,
    0x32, 0x11,
    0x63,
    0x7B, 0x7A,
    0x36, 0x0D,
    0x30, 0x07,
    0x30, 0x11,
])


def build():
    text = b"COSMAC VIP PRINTER TEST\r\n"
    chars = bytes(range(0x20, 0x7F))
    for i in range(0, len(chars), 32):
        text += chars[i:i + 32] + b"\r\n"
    text += b"END OF TEST\r\n"
    assert len(CODE) == TEXT_ADDR
    return CODE + text + b"\x00"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("output", help="output .bin file")
    args = parser.parse_args()
    with open(args.output, "wb") as f:
        f.write(build())


if __name__ == "__main__":
    main()
