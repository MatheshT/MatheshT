#!/usr/bin/env python3
"""
Sigma Detection Rule Validator (stdlib-only structural checker)
Author: Mathesh T
"""
import argparse
import re
import sys
from pathlib import Path
from typing import List, Tuple

REQUIRED_KEYS = ('title', 'id', 'status', 'description', 'logsource', 'detection', 'level')
VALID_STATUSES = {'experimental', 'test', 'stable', 'deprecated', 'unsupported'}
VALID_LEVELS = {'informational', 'low', 'medium', 'high', 'critical'}
UUID_RE = re.compile(r'^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$')


def validate_sigma_structure(yaml_content: str) -> Tuple[bool, List[str]]:
    """Validate top-level Sigma fields, enums, UUID id, and detection condition."""
    errors: List[str] = []
    top_level = {}
    in_detection = False
    has_condition = False

    for line in yaml_content.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith('#'):
            continue
        if not line[0].isspace() and ':' in line:
            key, val = line.split(':', 1)
            key = key.strip()
            top_level[key] = val.strip().strip('"\'')
            in_detection = key == 'detection'
        elif in_detection and stripped.startswith('condition:'):
            cond_val = stripped.split(':', 1)[1].strip()
            if cond_val:
                has_condition = True

    for req in REQUIRED_KEYS:
        if req not in top_level:
            errors.append(f"Missing required field: '{req}'")

    rule_id = top_level.get('id', '')
    if 'id' in top_level and not UUID_RE.match(rule_id):
        errors.append(f"Invalid UUID for 'id': '{rule_id}'")

    status = top_level.get('status', '').lower()
    if 'status' in top_level and status not in VALID_STATUSES:
        errors.append(f"Invalid 'status': '{status}' (expected one of {sorted(VALID_STATUSES)})")

    level = top_level.get('level', '').lower()
    if 'level' in top_level and level not in VALID_LEVELS:
        errors.append(f"Invalid 'level': '{level}' (expected one of {sorted(VALID_LEVELS)})")

    if 'detection' in top_level and not has_condition:
        errors.append("Missing 'detection.condition' expression")

    return len(errors) == 0, errors


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description='Validate structural requirements of a Sigma YAML rule.')
    parser.add_argument('path', help='Path to Sigma YAML rule file.')
    args = parser.parse_args(argv)

    rule_path = Path(args.path)
    if not rule_path.is_file():
        print(f"[!] File not found: {rule_path}", file=sys.stderr)
        return 2

    ok, errors = validate_sigma_structure(rule_path.read_text(encoding='utf-8'))
    if ok:
        print(f"[+] VALID: {rule_path}")
        return 0

    print(f"[!] INVALID: {rule_path}", file=sys.stderr)
    for err in errors:
        print(f"    - {err}", file=sys.stderr)
    return 1


if __name__ == '__main__':
    raise SystemExit(main())
