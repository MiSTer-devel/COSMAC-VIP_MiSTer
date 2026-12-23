# Tools

The Python scripts run on a PC with Python 3. vip-serial.sh runs on MiSTer.

| Tool | Purpose |
| --- | --- |
| wav-to-tap.py | Convert a WAV tape recording to .tap |
| vip-tape.py | Convert between memory images and .tap |
| fpb-tape.py | Make a VP-701 Floating Point BASIC tape |
| printer-test.py | Make a printer test program |
| vip-serial.sh | Bridge the core's serial port to TCP port 2323 |

## wav-to-tap.py

```sh
python tools/wav-to-tap.py source.wav output.tap
```

- Input must be uncompressed PCM
- Adjust difficult recordings with `--channel`, `--threshold`, `--hysteresis`, `--baseline-ms` or `--invert`

## vip-tape.py

```sh
python tools/vip-tape.py encode source.bin output.tap
python tools/vip-tape.py decode source.tap output.bin
```

- encode matches the format and timing of the monitor's Tape Write (key F)
- decode reads a tape as the monitor's Tape Read (key B) does, which is useful for checking a WAV transfer
- `--block` picks a recording when a tape holds more than one
- `--level` forces the EF2 polarity

## fpb-tape.py

```sh
python tools/fpb-tape.py image.bin output.tap
```

- Floating Point BASIC's bootstrap page has its own tape format, which vip-tape.py cannot make
- `--start` and `--end` set the range in hex; the default is 0100-3FFF

## printer-test.py

```sh
python tools/printer-test.py output.bin
```

- Prints a banner, every printable ASCII character and END OF TEST
- Uses the same OUT 3 / Q / EF3 handshake as published printer software
- See [printer capture](../docs/PRINTER.md)

## vip-serial.sh

See [serial monitor](../docs/BOOT.md#serial-monitor).
