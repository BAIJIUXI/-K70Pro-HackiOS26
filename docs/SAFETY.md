# Safety rules

- Keep Android intact during early research.
- Prefer reversible temporary boot; do not repartition for the first milestone.
- Never flash unverified images to persistent partitions.
- Do not casually modify `super`, `boot`, `vendor_boot`, `dtbo`, `vbmeta` or GPT.
- Back up important data and confirm a tested recovery path before boot-chain experiments.
- Never assume another device's boot image, device tree, firmware or kernel works on `manet`.
- Do not publish private dumps, serial numbers, IMEIs, keys, tokens or proprietary firmware.
- Stop if the loader reports an unexpected memory map, partition layout or device identity.
- This is experimental research and may never reach a usable iOS boot.
