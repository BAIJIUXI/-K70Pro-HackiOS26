# Redmi K70 Pro Device Baseline

## Device
- Model: 23117RK66C
- Codename: manet
- SoC: Qualcomm SM8650
- Platform: pineapple
- Architecture: ARM64
- OS: OS4.0.4.0.XNMCNXM
- Kernel: 6.1.157
- Recorded active slot: _a

## Observed partitions
- uefi_a / uefi_b: 5242880 bytes
- boot_a / boot_b: 100663296 bytes
- vendor_boot_a / vendor_boot_b: 100663296 bytes
- dtbo_a / dtbo_b: 25165824 bytes

## Hardware research
- GPU: Adreno 750
- GPU interface: Qualcomm KGSL Gen7
- GMU: Qualcomm Gen7 GMU
- Storage controller: 1d84000.ufshc

## Unverified
- Active display panel
- Touch controller
- UEFI display handoff
- USB/ADB after UEFI boot
- XNU driver compatibility
- Darwin system boot

## Safety
Do not flash generated images.
Do not overwrite uefi_a/b, boot, vendor_boot,
dtbo or vbmeta during initial research.
Use temporary boot only.
