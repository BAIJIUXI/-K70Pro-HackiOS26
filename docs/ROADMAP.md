# Roadmap

## Phase 0 — research baseline
- [ ] Confirm device identity and exact firmware build.
- [ ] Document bootloader state and recovery path.
- [ ] Identify authoritative `manet` kernel/device-tree sources.
- [ ] Establish reproducible host build environment.

## Phase 1 — reversible loader
- [ ] Select a loader/UEFI approach with evidence of Qualcomm ARM64 support.
- [ ] Review source and handoff ABI.
- [ ] Capture logs without modifying Android partitions.
- [ ] Prove reliable return/recovery to Android.

## Phase 2 — platform bring-up
- [ ] CPU topology, timer, interrupts and memory map.
- [ ] Debug console and stable early boot.
- [ ] Display output and touch input.

## Phase 3 — XNU feasibility
- [ ] Audit XNU source, license and platform assumptions.
- [ ] Identify missing SoC/platform abstractions.
- [ ] Build an experimental kernel only after platform groundwork exists.
- [ ] Document patches and reproducible test results.

## Phase 4 — system environment
- [ ] Determine lawful and technically consistent system-image acquisition.
- [ ] Establish root filesystem access and boot environment.
- [ ] Validate read-only access and integrity before write support.

## Phase 5 — drivers
- [ ] Storage, USB, power and thermal.
- [ ] Wi-Fi/Bluetooth.
- [ ] GPU acceleration.
- [ ] Camera, audio and sensors.

No phase is complete without reproducible logs, source references and a tested recovery procedure.
