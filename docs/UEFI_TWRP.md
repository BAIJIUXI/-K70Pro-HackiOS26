# K70 Pro UEFI TWRP Build

## Upstream
- Repository: https://github.com/oosexgang/xnu-uefi
- Version: v0.8.0
- TWRP guide: https://github.com/oosexgang/xnu-uefi/blob/v0.8.0/boot/opencore/Docs/TWRP.md
- Release: https://github.com/oosexgang/xnu-uefi/releases/tag/v0.8.0

## Non-installing build

Use only:
Darwin-OpenCore-TWRP.zip

Do not use:
Darwin-OpenCore-TWRP-install.zip

The non-installing ZIP runs in TWRP or OrangeFox and generates device-specific EFI files without writing Android boot partitions.

Expected output:
- UEFI-NAME.img: OpenDuet and loader, without XNU kernel.
- Darwin-NAME.img: may include kernel and RAM disk if supplied.
- EFI/: generated EFI configuration.
- REPORT.md: device compatibility report.
- dump/: collected device information; keep private.

## Temporary boot

Copy the generated UEFI image to a computer.

Check fastboot:
fastboot devices

Temporary boot:
fastboot boot UEFI-NAME.img

Do not use fastboot flash.

A restart should return to Android.

## Redmi K70 Pro / manet

Target:
- SoC: Qualcomm SM8650
- GPU: Adreno 750
- Architecture: ARM64

Known upstream caveat:
The upstream v0.8.0 TWRP guide says eUSB2 support is not implemented for Snapdragon 8 Gen 2 and newer. K70 Pro may therefore start UEFI without working USB ADB.

Display support also depends on correct device-tree information.

Generating UEFI does not provide a compatible XNU kernel or iOS system image. UEFI-only output may wait for a kernel.

K70 Pro compatibility is not yet verified.

## Safety

1. Back up important data.
2. Use the non-installing ZIP only.
3. Save REPORT.md and generated EFI files.
4. Check warnings before booting.
5. Use fastboot boot only.
6. Never overwrite uefi_a, uefi_b, boot, vendor_boot or vbmeta during initial research.
7. Do not publicly upload raw device dumps, private firmware or identifying logs.

## Project status

- [x] Upstream UEFI v0.8.0 submodule added.
- [x] K70 Pro device-tree research started.
- [ ] TWRP-generated UEFI tested on manet.
- [ ] Display compatibility verified.
- [ ] USB/ADB compatibility verified.
- [ ] XNU kernel adapted.
- [ ] Darwin system boot tested.
