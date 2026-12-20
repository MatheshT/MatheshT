#!/usr/bin/env python3
"""
Wazuh Custom Rule XML Validator (stdlib-only)
Author: Mathesh T
"""
import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Tuple


def validate_wazuh_xml(xml_content: str) -> Tuple[bool, List[str]]:
    """Validate well-formed XML plus Wazuh <group> and <rule> basics."""
    errors: List[str] = []
    try:
        root = ET.fromstring(xml_content)
    except ET.ParseError as exc:
        return False, [f"XML parse error: {exc}"]

    if root.tag != 'group':
        errors.append(f"Expected root tag <group>, found <{root.tag}>")
        return False, errors

    group_name = root.attrib.get('name', '')
    if not group_name:
        errors.append("Missing 'name' attribute on <group>")
    elif not group_name.endswith(','):
        errors.append(f"Wazuh group name should end with a trailing comma: '{group_name}'")

    rules = root.findall('rule')
    if not rules:
        errors.append("No <rule> elements found inside <group>")

    for rule in rules:
        rule_id = rule.attrib.get('id', '')
        level = rule.attrib.get('level', '')
        if not rule_id.isdigit():
            errors.append(f"Invalid or missing numeric rule id: '{rule_id}'")
        elif not (100000 <= int(rule_id) <= 120000):
            errors.append(f"Custom rule id outside standard local range (100000-120000): '{rule_id}'")
        if not level.isdigit() or not (0 <= int(level) <= 16):
            errors.append(f"Rule {rule_id or '?'} has invalid level: '{level}' (expected 0-16)")
        desc = rule.findtext('description')
        if not desc or not desc.strip():
            errors.append(f"Rule {rule_id or '?'} is missing a non-empty <description>")

    return len(errors) == 0, errors


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description='Validate a Wazuh custom detection rules XML file.')
    parser.add_argument('path', help='Path to Wazuh XML rule file.')
    args = parser.parse_args(argv)

    xml_path = Path(args.path)
    if not xml_path.is_file():
        print(f"[!] File not found: {xml_path}", file=sys.stderr)
        return 2

    ok, errors = validate_wazuh_xml(xml_path.read_text(encoding='utf-8'))
    if ok:
        print(f"[+] VALID: {xml_path}")
        return 0

    print(f"[!] INVALID: {xml_path}", file=sys.stderr)
    for err in errors:
        print(f"    - {err}", file=sys.stderr)
    return 1


if __name__ == '__main__':
    raise SystemExit(main())
