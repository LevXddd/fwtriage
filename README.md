# fwtriage

Inspect a small firmware image or binary from the command line. The tool reads the file as bytes, computes its SHA-256 digest and reports signature matches and high-entropy regions. It never executes the input.

## Try the included sample

Use Python 3.12 or later. The CLI uses only the standard library.

```sh
git clone https://github.com/LevXddd/fwtriage.git
cd fwtriage
python3 project.py --summary samples/combined.bin
```

```text
Size: 176520 bytes
SHA-256: e0993f30604c68e2957a76354868519545cf2774c72a5065bf94425cda178548
File type: ELF executable
Entropy: 6.22 bits/byte
High-entropy windows: 37
Signature matches: 2
         0  ELF executable
    174832  PNG image
```

The first match is the ELF header. The second is a four-byte PNG prefix near the end of the file. Inspect the bytes at offset `174832` to investigate that match. A prefix alone cannot establish whether the image is complete or valid.

## Reading a report

| Signal | Interpretation |
| --- | --- |
| SHA-256 | Compare two runs to check whether the input bytes changed. |
| File type | A short signature at offset zero suggests a format. |
| Entropy | The distribution of byte values across the file, in bits per byte. |
| High-entropy windows | Non-overlapping 256-byte chunks scoring at least 7 bits per byte. Compression, encryption and structured data can all produce high scores. |
| Signature matches | Decimal byte offsets for ELF, ZIP, gzip, PNG, PDF and JPEG prefixes, including the header. |

Omit `--summary` to print individual window scores and printable ASCII runs of at least four characters. Inspect full output locally before sharing it. Extracted strings may include credentials or personal data.

The scanner reads the whole file into memory. Use small regular files. It does not parse complete file structures, unpack archives or extract embedded objects.

## Development

This project began as my CS50P final project. I wanted to understand how much information I could recover from a binary with a few byte-level operations. The [implementation notes](docs/README.md) describe the algorithms and their limits.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```
