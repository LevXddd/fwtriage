# How fwtriage reads a file

The [command line](main.md) reads one binary into memory. Every analysis uses the same bytes so that offsets and the SHA-256 digest refer to the same input.

```mermaid
flowchart LR
    A[File bytes] --> B[SHA-256]
    A --> C[Header and signature scan]
    A --> D[Byte frequencies]
    D --> E[File and window entropy]
    A --> F[Printable ASCII runs]
    B --> G[Report]
    C --> G
    E --> G
    F -->|Full output only| G
```

Start with [header detection](detect_filetype.md) and [signature offsets](carve_embedded.md) to see why one file can match several formats. Compare [whole-file entropy](entropy.md) with [local window scores](entropy_map.md). The full report adds [printable strings](extract_strings.md).

The [regression tests](../test_project.py) cover small synthetic inputs and the repository sample.
