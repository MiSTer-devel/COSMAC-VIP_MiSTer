# Tape playback

The core plays VIP tapes from .tap files or from a real player on the ADC input. Recording is not supported.

## Playing a .tap file

1. Set Tape > Tape Input to Virtual
2. Choose Load Tape and select a .tap; the VIP keeps running
3. In the monitor, enter the four-digit destination address, press hex B, then enter the page count
4. Choose Play from Start, which closes the menu and starts the tape

- To play again, choose Play from Start
- The [monitor boot key](BOOT.md) explains how to reach the monitor
- Turn System > Serial off to use either tape input

## Playing from a cassette player

1. Set Tape > Tape Input to ADC
2. Start the monitor's tape read as above
3. Play the cassette

If the player reverses polarity, change ADC Phase.

## Making .tap files

The [tape tools](../tools/README.md) convert WAV recordings and memory images.

## TAP format

| Offset | Size | Contents |
| --- | --- | --- |
| 0 | 4 bytes | VIP1 |
| 4 | 4 bytes | Interval count |
| 8 | 4 bytes each | Intervals |

- All integers are 32-bit little-endian
- Interval bit 31 is the EF2 pin level; bits 30:0 are the duration in microseconds
- The payload limit is 8 MiB
