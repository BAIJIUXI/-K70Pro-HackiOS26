# HackiOS GSI — Redmi K70 Pro

<badge-placeholder>

## Real Device Compatibility

Device: Xiaomi Redmi K70 Pro (manet)
SoC: Snapdragon 8 Gen 3 (SM8650)
Architecture: ARM64

| Component | Status |
|---|---|
| GSI boot and runtime | Working |
| Wi-Fi | Working normally |
| Bluetooth | Working normally |
| GPU | Not working correctly |

The GSI has successfully booted and run on the
Redmi K70 Pro. GPU compatibility remains under investigation.

## Original Project & Author Credits

This GSI is based on the upstream HackiOS project.
It is NOT an original implementation created by this repository.

Upstream repository:
https://github.com/oosexgang/hakios-xnu-kernel

Upstream GSI branch:
https://github.com/oosexgang/hakios-xnu-kernel/tree/gsi

GSI-specific source attribution:
- Original fork: https://github.com/oosexgang/hakios-gsi
- Author identified by upstream NOTICE.md: vcvkk
- Referenced upstream commit: 39b2010b

Upstream project notices and licenses:
https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/NOTICE.md

All third-party components retain their respective
authors and applicable licenses.

## Original GSI Image

Image: HackiOS-GSI-iOS27.2-arm64.img.xz

Download:
https://drive.google.com/file/d/1FKeFIig5hh92RVkNp7Mi3KDN7nO36Bj5/view

SHA-256:
1e0526052f11eb77bb7e532b631625b4518a0ae8a1a997cbc290d659fa3ee5b5

## Our Independent Work

This repository documents:
- Redmi K70 Pro device testing
- GSI compatibility research
- Wi-Fi and Bluetooth test results
- GPU troubleshooting
- Device-specific adaptation

We do not claim ownership of the original GSI or upstream source.

## Navigation

- [Upstream GSI source](https://github.com/oosexgang/hakios-xnu-kernel/tree/gsi)
- [Upstream installation guide](https://github.com/oosexgang/hakios-xnu-kernel/blob/gsi/doc/gsi/install.md)
- [Our detailed GSI documentation](docs/gsi/README.md)
- [Our main project branch](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/tree/main)

---

# K70Pro-HackiOS26

Experimental research scaffold for Redmi K70 Pro (`manet`) and investigation of a reversible XNU/iOS 26 boot path.

> This is not a working iOS 26 port. It contains no compatible XNU kernel, EFI loader, Apple system image, proprietary firmware, or verified K70 Pro drivers. No successful boot is claimed.

## Target
- Device: Redmi K70 Pro
- Codename: `manet`
- SoC: Qualcomm SM8650 / Snapdragon 8 Gen 3
- Architecture: ARM64

## Goals
1. Research a reversible temporary boot path without repartitioning or replacing Android.
2. Establish device-specific firmware/UEFI handoff.
3. Evaluate XNU platform compatibility.
4. Bring up debug output, display and touch first.
5. Investigate storage, USB, power, networking and GPU separately.

## Important technical reality
iOS is not a generic ARM64 operating system. A port requires compatible firmware handoff, SoC/platform support in XNU, a coherent boot environment and system image, plus device-specific drivers and services. An iPhone IPSW or another Android device's kernel is not automatically compatible with `manet`.

## Layout
```text
docs/       architecture, device notes, safety, roadmap, driver matrix
config/     example target configuration
scripts/    host checks and artifact checksum verification
artifacts/  local-only binary outputs (not committed)
research/   upstream source references
```

## Memory boot clarification
Temporary/memory boot means the loader and minimum boot payload are staged transiently (for example in RAM). It does **not** mean the entire iOS installation must be placed in RAM. The system root may be accessed separately from storage; the actual design remains to be proven.

## First steps
1. Read `docs/SAFETY.md`.
2. Record exact device firmware/build and bootloader state in a private lab log.
3. Review `docs/DRIVER_MATRIX.md`.
4. Run `scripts/check-host.sh`.
5. Add only legally obtained, verified artifacts locally.

No fake kernel, EFI binary, device tree or flashable ZIP is included. Do not flash unverified images or write to Android partitions during initial research.
