# Architecture

The project is split into independent layers:

1. Host tooling: reproducible build tools, hashing and log collection.
2. Temporary loader: reversible entry point; implementation TBD and must be proven on `manet`.
3. Firmware/platform handoff: CPU topology, memory map, timers, interrupts, clocks and device description.
4. XNU porting layer: ARM64 platform adaptations; a stock XNU build is not sufficient.
5. Boot environment: kernel, required caches/trust environment, root filesystem and startup services.
6. Drivers: display, touch, storage, USB, power, thermal, Wi-Fi/Bluetooth and GPU.

## First milestone
Prove a controlled loader handoff and capture reliable logs without modifying persistent Android partitions. A basic framebuffer is a later milestone. GPU acceleration is separate and substantially harder.
