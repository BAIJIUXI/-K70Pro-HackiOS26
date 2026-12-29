# HackiOS upstream release manifest

Repository:
https://github.com/oosexgang/xnu-uefi

Pinned project version: v0.8.0
Tag:
https://github.com/oosexgang/xnu-uefi/releases/tag/v0.8.0

## Recommended: non-installing TWRP ZIP

File: Darwin-OpenCore-TWRP.zip

Download:
https://github.com/oosexgang/xnu-uefi/releases/download/v0.8.0/Darwin-OpenCore-TWRP.zip

Size: 15148473 bytes
SHA256:
3ae96a988ec757b38767cef04783b9b89c47a882ba7bf11d69bd0753f83bcbc4

This is the first-choice package for reversible UEFI generation.
It does not write a partition.

## Not for initial testing: install ZIP

File: Darwin-OpenCore-TWRP-install.zip

Download:
https://github.com/oosexgang/xnu-uefi/releases/download/v0.8.0/Darwin-OpenCore-TWRP-install.zip

Size: 15149061 bytes
SHA256:
3b3dcda86103a8bd68fb91b1ee44c9342ce8143e3d1037ec8cf513e62fa70b0b

This variant modifies the recovery/boot path.
Do not use during initial K70 Pro research.

## Checksums

Official checksum file:
https://github.com/oosexgang/xnu-uefi/releases/download/v0.8.0/SHA256SUMS

## Version policy

Keep v0.8.0 pinned for reproducible research.
Review newer upstream releases separately before upgrading.

## Target

Redmi K70 Pro
Codename: manet
SoC: Qualcomm SM8650
Architecture: ARM64

Compatibility with manet is not yet verified.
