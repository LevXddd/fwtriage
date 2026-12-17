"""Regression tests for byte analysis and the public command line."""

import subprocess
import sys
from pathlib import Path

from project import (
    calculate_the_entropy,
    carve_embedded,
    detect_filetype,
    entropy_map,
    extract_strings,
)

ROOT = Path(__file__).resolve().parent


def test_detect_filetype():
    assert detect_filetype(b"\x7fELF\x02\x01") == "ELF executable"
    assert detect_filetype(b"PK\x03\x04data") == "ZIP archive"
    assert detect_filetype(b"Hello world") == "unknown"
    assert detect_filetype(b"x%PDF") == "unknown"
    assert detect_filetype(b"") == "unknown"


def test_extract_strings():
    assert extract_strings(b"\x00\x01hello\x00\xff") == ["hello"]
    assert extract_strings(b"\x00hi\x00") == []
    assert extract_strings(b"GET /update HTTP\x00") == ["GET /update HTTP"]
    assert extract_strings(b"abc\x7fLAST") == ["LAST"]
    assert extract_strings(b" !~", min_len=3) == [" !~"]


def test_calculate_the_entropy():
    assert calculate_the_entropy(b"AAAA") == 0.0
    assert calculate_the_entropy(b"AABB") == 1.0
    assert calculate_the_entropy(b"") == 0.0
    assert calculate_the_entropy(bytes(range(256))) == 8.0


def test_entropy_map():
    data = bytes(256) + bytes(range(256)) + bytes(range(128))
    assert entropy_map(data) == {256: 8.0, 512: 7.0}
    assert entropy_map(b"A" * 512) == {}
    assert entropy_map(b"") == {}


def test_carve_embedded():
    assert carve_embedded(b"%PDF\x89PNG%PDF") == [
        (0, "PDF document"), (4, "PNG image"), (8, "PDF document")
    ]
    assert carve_embedded(b"PK\x03") == []


def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(ROOT / "project.py"), *args],
        capture_output=True, text=True, cwd=ROOT, timeout=10,
    )


def test_sample_summary():
    result = run_cli("--summary", "samples/combined.bin")
    assert result.returncode == 0, result.stderr
    assert "File type: ELF executable" in result.stdout
    assert "SHA-256: e0993f30604c68e2957a76354868519545cf2774c72a5065bf94425cda178548" in result.stdout
    assert "174832  PNG image" in result.stdout
    assert "Printable ASCII strings" not in result.stdout


def test_cli_rejects_directory():
    result = run_cli("samples")
    assert result.returncode != 0
    assert "regular file" in result.stderr
    assert "Traceback" not in result.stderr
