# Driver and bring-up matrix

| Subsystem | Priority | State | Evidence required |
|---|---:|---|---|
| Temporary loader / handoff | P0 | Not implemented | Reproducible boot log on `manet` |
| CPU / interrupts / timer | P0 | Unknown | XNU early boot diagnostics |
| Memory map / IOMMU | P0 | Unknown | Validated map and DMA tests |
| Debug output | P0 | Unknown | Captured early boot log |
| Display scanout | P1 | Unknown | Stable framebuffer output |
| Touch input | P1 | Unknown | Correct coordinates/orientation |
| Storage / root filesystem | P1 | Unknown | Read-only mount and integrity checks |
| USB | P1 | Unknown | Stable host/device communication |
| Power / thermal | P1 | Unknown | Safe temperature and power behavior |
| Wi-Fi / Bluetooth | P2 | Unknown | Driver and firmware proof |
| GPU acceleration | P3 | Unknown | Driver, firmware, memory and rendering tests |
| Camera / audio / sensors | P4 | Unknown | Per-device validation |

Android support for a component does not prove it works in the target boot environment.
