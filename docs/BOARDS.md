# Expansion boards

All options are on the System page of the OSD.

| Option | Settings | Default |
| --- | --- | --- |
| RAM | 4K, 8K, 16K, 32K, 2K (stock) | 4K |
| Keyboard | Hex keypads, ASCII | Hex keypads |
| Elf panel | Off, On | Off |
| Color | Auto, None, VP-590 | Auto |
| Sound | Auto, None, VP-595, Supersound | Auto |
| Voices | 2, 4 (VP-551) | 2 |
| Tempo | 50 to 250 Hz | 100 Hz |
| Drum card | Off, PAiA | Off |

- Voices, Tempo and Drum card appear only with Supersound selected
- Auto fits the VP-590 and VP-595 after loading a .c8x file and removes them after any other program

## RAM

- 2K is the stock VIP; 4K is a VIP filled with RCA's VP-44 kit
- 8K, 16K and 32K add VP-570 4K boards from 1000 up
- Changing RAM resets the machine
- CHIP-8 puts its display at the top of on-board RAM: 0700 with 2K, 0F00 otherwise

## VP-590 color

- Adds color for CHIP-8X and other VP-590 software
- Switches the CPU clock to 1.79 MHz, as on real hardware
- Disables the B/W palette option

## VP-595 sound

- CDP1863 tone generator; replaces the on-board beeper

## Supersound

Joe Weisbecker's VIP Supersound card (July 1978), built from his schematic. RCA's VP-550 Super Sound appears to be the same design, but this has not been checked against a VP-550 manual.

- Two CDP1863 tone channels, each with four octaves and 16 volume steps
- Registers are memory writes at 8001-8030
- Tempo sets the rate of the card's interrupt oscillator, a knob on the real card
- The beeper is silent while the card is fitted, since the manual says to disconnect the speaker
- Voices > 4 adds a second card at 4001-4030 for channels C and D, as Emma 02 does for the VP-551
- Weisbecker's Pin-8 player and its tunes load as .bin; the 4-channel Pin-8 needs Voices > 4

The drum card adds the four PAiA EK-2 triggers from the July 1978 VIP wiring: clave, conga, snare and heavy bass. The drum sounds are synthesized.

## ASCII keyboard

With Keyboard set to ASCII, the PC keyboard acts as a VP-601/611 on the I/O port and both hex keypads are off.

| PC key | Effect |
| --- | --- |
| Caps Lock | Toggles upper case only; on by default |
| Backspace | Sends 08 |
| Delete | Sends 7F |
| Ctrl | Follows the VP-601 table |

VP-700 BASIC uses this keyboard. Select 32K RAM and use Load Binary. In BASIC, Backspace erases and Delete moves the cursor forward.

## Elf panel

Adds the COSMAC Elf's port 4 for Elf programs that use the front panel. It is not part of a real VIP.

| Panel part | Connection | Control |
| --- | --- | --- |
| Two hex displays | OUT 4 | Shown in the overlay |
| Eight data switches | INP 4 | Hex keypad; each key shifts in a digit, so 3 then A gives 3A |
| IN button | EF4 | Enter |
| Q LED | Q | Shown in the overlay |

The overlay sits below the picture, or over its bottom edge when borders are hidden.
