#!/usr/bin/env python3
"""
Wazuh JSON Syslog Event Parser & Alert Triage Utility
Author: Mathesh T
"""
import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, Optional, Tuple


def parse_alert(line: str) -> Tuple[Optional[str], Optional[int]]:
    """Return (rule_id, rule_level) from a single Wazuh JSON alert line."""
    try:
        data = json.loads(line)
    except (json.JSONDecodeError, TypeError):
        return None, None
    if not isinstance(data, dict):
        return None, None
    rule = data.get('rule')
    if not isinstance(rule, dict):
        return None, None
    return rule.get('id'), rule.get('level')


def parse_alert_details(line: str) -> Optional[Dict[str, Any]]:
    """Extract rule id, level, description, and agent name from a Wazuh JSON line."""
    try:
        data = json.loads(line)
    except (json.JSONDecodeError, TypeError):
        return None
    if not isinstance(data, dict):
        return None
    rule = data.get('rule') if isinstance(data.get('rule'), dict) else {}
    agent = data.get('agent') if isinstance(data.get('agent'), dict) else {}
    return {
        'rule_id': rule.get('id'),
        'level': rule.get('level'),
        'description': rule.get('description'),
        'agent': agent.get('name'),
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description='Parse Wazuh JSONL alert logs and filter by minimum level.')
    parser.add_argument('path', nargs='?', help='Path to JSONL alert file. Reads from stdin if omitted.')
    parser.add_argument('--min-level', type=int, default=0, help='Only show alerts with level >= N.')
    args = parser.parse_args(argv)

    if args.path:
        log_path = Path(args.path)
        if not log_path.is_file():
            print(f"[!] File not found: {log_path}", file=sys.stderr)
            return 2
        lines = log_path.read_text(encoding='utf-8').splitlines()
    else:
        lines = sys.stdin.read().splitlines()

    matched = 0
    for line in lines:
        if not line.strip():
            continue
        details = parse_alert_details(line)
        if not details or details['rule_id'] is None:
            continue
        level = details['level'] if isinstance(details['level'], int) else 0
        if level >= args.min_level:
            matched += 1
            print(f"[level={level}] rule={details['rule_id']} agent={details['agent'] or '-'} :: {details['description'] or '-'}")
    print(f"[*] Matched {matched} alert(s).")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
