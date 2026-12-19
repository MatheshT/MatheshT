#!/usr/bin/env python3
"""
Network Packet Capture Header Validator & Flow Analyzer Entrypoint
Author: Mathesh T
"""
import argparse
import sys
from pathlib import Path

PCAP_MAGIC = {
    b'\xd4\xc3\xb2\xa1': ('PCAP', 'little-endian', 'microsecond'),
    b'\xa1\xb2\xc3\xd4': ('PCAP', 'big-endian', 'microsecond'),
    b'\x4d\x3c\xb2\xa1': ('PCAP', 'little-endian', 'nanosecond'),
    b'\xa1\xb2\x3c\x4d': ('PCAP', 'big-endian', 'nanosecond'),
    b'\x0a\x0d\x0d\x0a': ('PCAPNG', 'section-header', 'variable'),
}


def inspect_pcap_header(pcap_path: Path):
    """Identify capture format and byte order from the first 4 magic bytes."""
    with pcap_path.open('rb') as f:
        magic = f.read(4)
    return PCAP_MAGIC.get(magic)


def analyze_flow(pcap_path: str) -> int:
    """Validate the capture file and print its format summary."""
    path = Path(pcap_path)
    if not path.is_file():
        print(f"[!] Capture file not found: {path}", file=sys.stderr)
        return 2

    info = inspect_pcap_header(path)
    if info is None:
        print(f"[!] Unrecognized PCAP/PCAPNG header: {path}", file=sys.stderr)
        return 1

    fmt, endian, precision = info
    size_bytes = path.stat().st_size
    print(f"[+] Valid {fmt} capture: {path} ({size_bytes} bytes, {endian}, {precision} timestamps)")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description='Validate a PCAP/PCAPNG capture file header.')
    parser.add_argument('pcap_path', help='Path to the .pcap or .pcapng file.')
    args = parser.parse_args(argv)
    return analyze_flow(args.pcap_path)


if __name__ == '__main__':
    raise SystemExit(main())
