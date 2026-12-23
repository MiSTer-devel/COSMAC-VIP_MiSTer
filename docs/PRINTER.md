# Printer capture

The core sends printer output to MiSTer's UART, where it can be saved to a file.

## Setup

- Set System > Printer to UART
- Set MiSTer's UART connection to None
- Stop the [serial bridge](BOOT.md#serial-monitor) if it is running

Printer mode takes over the UART until Printer is set to Off.

## Capturing

1. In an SSH session on MiSTer, start the capture below, with a new filename each time
2. Run the VIP program
3. Press Ctrl+C when it finishes

```sh
(
    set -C
    tty=/dev/ttyS1
    saved=$(stty -F "$tty" -g) || exit 1
    trap 'stty -F "$tty" "$saved"' EXIT
    trap 'exit 0' INT TERM
    stty -F "$tty" 9600 raw -echo -ixon -ixoff -crtscts cs8 -parenb -cstopb clocal || exit 1
    cat "$tty" > /media/fat/vip-print.bin
)
```

The file holds seven-bit printer data, including control characters.

## Testing the setup

Make a test program with [printer-test.py](../tools/README.md) and load it with Load Binary. It finishes in under a second with nothing on screen. The capture should hold its 139 bytes of text.

## For programmers

| Signal | Use |
| --- | --- |
| OUT 3 | Data |
| Q | Strobe |
| EF3 | Busy; shared with the hex keypad |

- Leave zero in the output latch before using Q for another purpose
- Sound hardware that shares OUT 3 or Q can respond to printer writes
