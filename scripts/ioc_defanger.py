#!/usr/bin/env python3
"""
Automated IOC Defanging & Refanging Utility
Author: Mathesh T
"""
import argparse
import re
import sys


def defang_ioc(text: str) -> str:
    """Safely defang URLs, domains, and IPv4 indicators without double-defanging."""
    # Avoid double-defanging already bracketed dots or hxxp schemes
    result = re.sub(r'\bhttp://', 'hxxp://', text, flags=re.IGNORECASE)
    result = re.sub(r'\bhttps://', 'hxxps://', result, flags=re.IGNORECASE)
    result = re.sub(r'(?<!\[)\.(?!\])', '[.]', result)
    return result


def refang_ioc(text: str) -> str:
    """Restore defanged indicators back to their original form."""
    result = re.sub(r'\bhxxp://', 'http://', text, flags=re.IGNORECASE)
    result = re.sub(r'\bhxxps://', 'https://', text, flags=re.IGNORECASE)
    result = result.replace('[.]', '.')
    return result


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description='Defang or refang IOC strings (URLs, IPs, domains).')
    parser.add_argument('text', nargs='?', help='IOC text to process. Reads from stdin if omitted.')
    parser.add_argument('--refang', action='store_true', help='Refang previously defanged IOCs.')
    args = parser.parse_args(argv)

    raw = args.text if args.text is not None else sys.stdin.read()
    output = refang_ioc(raw) if args.refang else defang_ioc(raw)
    print(output, end='' if args.text is None else '\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
