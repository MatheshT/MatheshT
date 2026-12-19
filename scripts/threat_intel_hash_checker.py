#!/usr/bin/env python3
"""
File Hash Calculator for Threat Intelligence Lookup
Author: Mathesh T
"""
import argparse
import hashlib
import sys
from pathlib import Path

SUPPORTED_ALGORITHMS = ('sha256', 'sha1', 'md5')


def calculate_hash(filepath: str, algorithm: str = 'sha256') -> str:
    """Stream a file in chunks and return its hex digest."""
    if algorithm not in SUPPORTED_ALGORITHMS:
        raise ValueError(f"Unsupported algorithm: {algorithm}")
    h = hashlib.new(algorithm)
    with open(filepath, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


def calculate_sha256(filepath: str) -> str:
    """Return the SHA-256 hex digest of a file."""
    return calculate_hash(filepath, 'sha256')


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description='Compute cryptographic hashes for IOC threat-intel lookups.')
    parser.add_argument('files', nargs='+', help='One or more file paths to hash.')
    parser.add_argument('--algo', choices=SUPPORTED_ALGORITHMS, default='sha256', help='Hash algorithm (default: sha256).')
    args = parser.parse_args(argv)

    exit_code = 0
    for name in args.files:
        p = Path(name)
        if not p.is_file():
            print(f"[!] Not a readable file: {p}", file=sys.stderr)
            exit_code = 1
            continue
        digest = calculate_hash(str(p), args.algo)
        print(f"{digest}  {p}")
    return exit_code


if __name__ == '__main__':
    raise SystemExit(main())
