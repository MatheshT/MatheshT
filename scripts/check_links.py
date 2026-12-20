#!/usr/bin/env python3
"""
Relative Markdown Link Checker (stdlib-only)
Author: Mathesh T
"""
import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple
from urllib.parse import unquote

LINK_RE = re.compile(r'\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
EXTERNAL_PREFIXES = ('http://', 'https://', 'mailto:', '#')


def find_broken_links(root: Path) -> List[Tuple[Path, str]]:
    """Scan all Markdown files under root and return (file, target) for broken relative links."""
    broken: List[Tuple[Path, str]] = []
    for md_file in sorted(root.rglob('*.md')):
        if '.git' in md_file.parts:
            continue
        content = md_file.read_text(encoding='utf-8')
        for match in LINK_RE.finditer(content):
            raw_target = match.group(1).strip()
            if not raw_target or raw_target.startswith(EXTERNAL_PREFIXES):
                continue
            target_path = unquote(raw_target.split('#', 1)[0])
            if not target_path:
                continue
            resolved = (md_file.parent / target_path).resolve()
            if not resolved.exists():
                broken.append((md_file, raw_target))
    return broken


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description='Verify relative links in Markdown files.')
    parser.add_argument('root', nargs='?', default='.', help='Root directory to scan (default: current directory).')
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"[!] Directory not found: {root}", file=sys.stderr)
        return 2

    broken = find_broken_links(root)
    if broken:
        for md_file, target in broken:
            rel = md_file.relative_to(root)
            print(f"[!] BROKEN: {rel} -> {target}", file=sys.stderr)
        print(f"[!] Found {len(broken)} broken relative link(s).", file=sys.stderr)
        return 1

    print(f"[+] All relative Markdown links under {root} are valid.")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
