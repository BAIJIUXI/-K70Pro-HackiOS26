# Proposed boot flow

```text
Existing device boot chain
        |
        v
Reversible temporary loader (TBD)
        |
        +--> collect boot parameters / memory map / logs
        |
        v
`manet` platform handoff
        |
        v
XNU-compatible early platform initialization (not implemented)
        |
        v
Kernel + required boot environment
        |
        v
Root filesystem / iOS userspace (not implemented)
```

Design sketch only, not an executable boot recipe. The exact boot chain, firmware interfaces, secure-boot constraints and handoff ABI must be researched and validated first.
