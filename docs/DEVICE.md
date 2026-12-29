# Device notes — Redmi K70 Pro (`manet`)

Known target:
- Product: Redmi K70 Pro
- Codename: `manet`
- SoC family: Qualcomm SM8650 / Snapdragon 8 Gen 3
- Architecture: ARM64

Before implementation, verify:
- exact HyperOS build fingerprint and firmware package;
- bootloader state and supported boot modes;
- boot chain and partition map from authoritative sources;
- matching device-tree and kernel-source revision;
- panel model, display path, touch controller;
- memory map, reserved regions, IOMMU and interrupt topology;
- storage controller and filesystem access.

Do not infer panel, GPU, touchscreen or firmware compatibility from codename alone. Keep raw dumps private and redact serial numbers, IMEI, credentials and keys.
