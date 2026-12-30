# K70Pro-HackiOS26

## Project Branch Navigation

Choose a development branch:

### GSI — Independent GSI Research

GSI source integration, installation documentation,
device compatibility, boot testing and GPU research.

- [Enter GSI Branch](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/tree/gsi)
- [GSI Documentation](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/blob/gsi/docs/gsi/README.md)

Original upstream source:
https://github.com/oosexgang/hakios-xnu-kernel/tree/gsi

### Main — Main Project Development

Main HackiOS26 project, UEFI research,
device architecture and development records.

- [Enter Main Branch](https://github.com/BAIJIUXI/-K70Pro-HackiOS26/tree/main)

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
