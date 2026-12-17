"""Inspect a small binary without executing it."""

import argparse
import hashlib
import sys
from collections import Counter
from math import log2
from pathlib import Path

SIGNATURES = {
    b"\x7fELF": "ELF executable",
    b"PK\x03\x04": "ZIP archive",
    b"\x1f\x8b": "gzip compressed",
    b"\x89PNG": "PNG image",
    b"%PDF": "PDF document",
    b"\xff\xd8\xff": "JPEG image",
}
CHUNK_SIZE = 256
ENTROPY_THRESHOLD = 7.0


def detect_filetype(data: bytes) -> str:
    """Return the first matching signature label at byte zero."""
    for signature, label in SIGNATURES.items():
        if data.startswith(signature):
            return label
    return "unknown"


def extract_strings(data: bytes, min_len: int = 4) -> list[str]:
    """Extract printable ASCII runs, including one ending at EOF."""
    results = []
    start = 0
    for index, byte in enumerate(data):
        if 32 <= byte <= 126:
            continue
        if index - start >= min_len:
            results.append(data[start:index].decode("ascii"))
        start = index + 1
    if len(data) - start >= min_len:
        results.append(data[start:].decode("ascii"))
    return results


def calculate_the_entropy(data: bytes) -> float:
    """Estimate Shannon entropy in bits per byte from observed frequencies."""
    total = 0.0
    for count in Counter(data).values():
        probability = count / len(data)
        total -= probability * log2(probability)
    return total


def entropy_map(data: bytes) -> dict[int, float]:
    """Map high-entropy windows to their starting byte offsets."""
    matches = {}
    for offset in range(0, len(data), CHUNK_SIZE):
        score = calculate_the_entropy(data[offset : offset + CHUNK_SIZE])
        if score >= ENTROPY_THRESHOLD:
            matches[offset] = score
    return matches


def carve_embedded(data: bytes) -> list[tuple[int, str]]:
    """List candidate signatures in file order, including the header."""
    matches = []
    for signature, label in SIGNATURES.items():
        offset = data.find(signature)
        while offset != -1:
            matches.append((offset, label))
            offset = data.find(signature, offset + 1)
    return sorted(matches)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="path to a binary file")
    parser.add_argument(
        "--summary", action="store_true",
        help="omit extracted text and individual entropy windows",
    )
    args = parser.parse_args()
    try:
        if not args.file.is_file():
            parser.error(f"expected a regular file: {args.file}")
        data = args.file.read_bytes()
    except OSError as exc:
        sys.exit(f"Cannot read {args.file}: {exc.strerror}")

    print(f"Size: {len(data)} bytes")
    print(f"SHA-256: {hashlib.sha256(data).hexdigest()}")
    print(f"File type: {detect_filetype(data)}")
    print(f"Entropy: {calculate_the_entropy(data):.2f} bits/byte")
    windows = entropy_map(data)
    print(f"High-entropy windows: {len(windows)}")
    signatures = carve_embedded(data)
    print(f"Signature matches: {len(signatures)}")
    for offset, label in signatures:
        print(f"  {offset:>8}  {label}")

    if not args.summary:
        for offset, score in windows.items():
            print(f"Entropy at offset {offset}: {score:.3f} bits/byte")
        print("Printable ASCII strings:")
        for text in extract_strings(data):
            print(f"  {text}")


if __name__ == "__main__":
    main()
