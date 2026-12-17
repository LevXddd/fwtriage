# Command line

```sh
python3 project.py --help
python3 project.py --summary samples/combined.bin
python3 project.py samples/combined.bin
```

The [entry point](../project.py) accepts one regular file. A missing path, directory or read failure produces a diagnostic on standard error and a nonzero exit status.

Both modes print the size, SHA-256 digest, header label, whole-file entropy, window count and signature offsets. The summary skips string extraction and omits individual window scores. The full report can be much longer and may contain sensitive text.

Memory usage grows with input size and the number of matches. The CLI is intended for small samples.
