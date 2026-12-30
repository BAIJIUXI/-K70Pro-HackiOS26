# K70 Pro HackiOS 27 — Research Status
Date: 2026-12-30

## 1. Device target

- Device: Redmi K70 Pro
- Codename: manet
- SoC: Qualcomm SM8650 / Snapdragon 8 Gen 3
- Architecture: ARM64

## 2. Verified upstream sources

### Xiaomi official kernel source

Repository:
https://github.com/MiCode/Xiaomi_Kernel_OpenSource

Device branch:
bsp-manet-u-oss

Inspected commit:
56b6b3c2b66286242a7b46ef656cfa4ef138cf69

The commit identifies:
- Redmi K70 Pro Android U
- Qualcomm base tag:
  LA.VENDOR.14.3.0.r1-04800-r1.0.r1_00016.0
- Kernel configuration:
  manet_GKI_defconfig

This is an Android kernel source baseline, not an XNU port.

### Xiaomi SM8650 community

https://github.com/Xiaomi-SM8650

The organization lists Redmi K70 Pro (manet) as an SM8650 device.

Its README warns that the SM8650 device trees are still work in progress and that the platform was not yet booting in that project.

This is a warning about that Android bring-up effort, not proof that every possible boot method is impossible.

### HackiOS UEFI

https://github.com/oosexgang/xnu-uefi

The upstream README describes:
1. An unlocked bootloader and custom recovery are required.
2. The non-install TWRP ZIP generates a device-specific UEFI image.
3. That ZIP is described as not writing a partition.
4. The generated image is started using fastboot boot.
5. The UEFI runs from memory and can return to Android after reboot.
6. A separate install ZIP writes UEFI into the recovery partition and is a higher-risk option.

Important:
A ZIP that does not write a partition still requires the documented bootloader and recovery prerequisites.

Do not assume this workflow supports manet until its device configuration and handoff are verified.

### Apple XNU

https://github.com/apple-oss-distributions/xnu

XNU is the Darwin kernel used by macOS and iOS.
Its source includes platform-specific code for areas such as interrupts and atomics.

ARM64 support alone does not establish compatibility with Qualcomm SM8650.

## 3. Current engineering assessment

- No verified manet XNU boot is claimed by this project.
- No iOS 27 kernel or system image is included.
- No complete manet XNU driver set is available here.
- Display, touch, storage, USB, networking and GPU must be validated separately.
- A working Android driver does not prove XNU compatibility.

## 4. Next milestones

P0 — Read-only platform research:
- Confirm exact device firmware build.
- Confirm current bootloader state.
- Inspect the manet kernel source and device tree.
- Inspect HackiOS UEFI device support.
- Identify the boot handoff requirements.

P1 — Reversible loader:
- Prove a temporary loader path.
- Capture early boot logs.
- Confirm reliable return to Android.
- Do not overwrite boot, recovery or vendor_boot.

P2 — XNU feasibility:
- Audit XNU platform assumptions.
- Identify missing SM8650 platform support.
- Begin with debug output and early initialization.

P3 — Drivers:
- Display and touch.
- Storage and USB.
- Power and thermal.
- Wi-Fi and Bluetooth.
- GPU acceleration.

## 5. Safety rule

The first milestone must preserve the existing Android installation.

No repartitioning, recovery replacement or unverified flashable ZIP is part of the initial plan.

Every claimed milestone must include reproducible logs and source references.
