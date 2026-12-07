# PowerMate USB protocol notes

- USB IDs: vendor `0x077D` (Griffin Technology), product `0x0410` (PowerMate). `0x04AA` is the SoundKnob variant.
- Class: HID, one interrupt IN endpoint, reports of 6 bytes, no report ID.

## Input report

| Byte | Meaning |
|---|---|
| 0 | Button: `1` pressed, `0` released |
| 1 | Rotation since last report, signed 8-bit (positive = clockwise) |
| 2 | Unused |
| 3 | LED brightness (read-back) |
| 4 | LED status flags |
| 5 | LED multiplier |

## Linux

The kernel driver `drivers/input/misc/powermate.c` claims the device and exposes it as an input device:
`EV_REL / REL_DIAL` for rotation and `EV_KEY / BTN_0` for the button. hidraw is therefore not used on Linux.

## LED (not implemented)

The LED is controlled with vendor-specific control transfers (`bmRequestType 0x41`, `bRequest 0x01`),
which needs raw USB access (WinUSB/libusb) instead of HID. See the Linux kernel driver for the command set.
