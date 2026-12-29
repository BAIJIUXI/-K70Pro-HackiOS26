# K70 Pro UEFI Compatibility Audit

Date: 2026-12-30

## Current result

The upstream oosexgang/xnu-uefi repository
does not currently contain a Redmi K70 Pro (manet)
device profile.

Existing Xiaomi profiles:
- beryllium
- chenfeng
- redwood

There is a generic Qualcomm sm8xxx profile
that lists SM8650, but it is not a tested
K70 Pro board configuration.

## Required work

1. Create device/xiaomi/manet/
2. Create arch/arm64/boot/dts/manet/
3. Identify the actual memory map and framebuffer.
4. Inspect boot image format and bootloader behavior.
5. Verify USB and display handoff.
6. Generate a read-only device report.
7. Verify return to Android before XNU testing.

## Xiaomi source

Kernel branch:
https://github.com/MiCode/Xiaomi_Kernel_OpenSource/tree/bsp-manet-u-oss

Device tree:
https://github.com/MiCode/kernel_devicetree/tree/bsp-manet-u-oss

## Safety

Do not use generic SM8650 settings as
a tested manet configuration.

Do not flash the UEFI install ZIP.
Do not overwrite boot, vendor_boot or recovery.

The first milestone is a reversible
temporary boot with a verified return to Android.

## Upstream UEFI

https://github.com/oosexgang/xnu-uefi
