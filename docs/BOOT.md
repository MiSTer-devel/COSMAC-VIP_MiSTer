# Booting, ROMs and J-VIP

A real VIP enters its monitor only if key C is held when the RUN switch goes up. ROMs such as J-VIP use other held keys to pick other programs.

## RUN switch

F3 is the RUN switch: hold it for RESET, release it for RUN. Hold a keypad key through the release to pick the boot path, such as C for the monitor.

## Boot key

The OSD blocks keypad input, so System > Boot key sets the key held during an OSD reset.

| Setting | Starts |
| --- | --- |
| Auto (default) | The monitor until a program is loaded, then the program |
| None | The program in RAM |
| 3 | J-VIP: Life |
| 4 | J-VIP: Black Jack |
| A | J-VIP: CHIP-8 with Animal Race |
| C | The monitor |
| D | J-VIP: serial monitor |
| E | J-VIP: copies CHIP-8 to RAM |
| F | J-VIP: CHIP-8 with Pinball |

- The J-VIP settings need a J-VIP ROM
- Loading a program always starts it, whatever the setting

## Loading a ROM

- Load ROM (8000-FFFF) replaces the monitor with an image of up to 32K
- Images over 512 bytes are treated as J-VIP / VIP-S boards, with the reset latch those boards add
- Reload the core to restore boot0.rom

## Serial monitor

The J-VIP serial monitor can be reached from a terminal on another computer.

1. Copy [vip-serial.sh](../tools/vip-serial.sh) to /media/fat/Scripts and run it from the Scripts menu
2. Load a J-VIP ROM
3. Set System > Printer to Off, Serial to On and Boot key to D, then reset
4. Connect a raw TCP client, such as nc or PuTTY in Raw mode, to port 2323 on the MiSTer

- Telnet clients do not work
- The VIP is the host and the terminal is the remote device
- Run the script again to stop the bridge
- Serial disables tape input
