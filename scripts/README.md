# Defensive Tooling Scripts

Stdlib-only Python 3 utilities supporting SOC alert triage, IOC handling, detection engineering, hashing, capture validation, and repository QA.

| Script | Purpose | Example |
| :--- | :--- | :--- |
| [`ioc_defanger.py`](./ioc_defanger.py) | Defang or refang URLs, domains, and IPs without double-defanging | `python scripts/ioc_defanger.py "https://example.com"` |
| [`sigma_rule_validator.py`](./sigma_rule_validator.py) | Validate Sigma YAML required keys, UUID `id`, `status`, `level`, and `detection.condition` | `python scripts/sigma_rule_validator.py docs/detection-engineering/sigma_rules_for_privilege_escalation.yml` |
| [`validate_wazuh_xml.py`](./validate_wazuh_xml.py) | Validate Wazuh custom XML `<group>` naming, local rule IDs, levels, and descriptions | `python scripts/validate_wazuh_xml.py docs/detection-engineering/wazuh_custom_detection_rules.xml` |
| [`wazuh_event_parser.py`](./wazuh_event_parser.py) | Parse Wazuh JSONL alerts and filter by minimum rule level | `python scripts/wazuh_event_parser.py alerts.jsonl --min-level 10` |
| [`threat_intel_hash_checker.py`](./threat_intel_hash_checker.py) | Compute `sha256`, `sha1`, or `md5` hashes for IOC lookups | `python scripts/threat_intel_hash_checker.py --algo sha256 README.md` |
| [`pcap_flow_analyzer.py`](./pcap_flow_analyzer.py) | Verify PCAP/PCAPNG magic bytes, endianness, and timestamp precision | `python scripts/pcap_flow_analyzer.py capture.pcap` |
| [`check_links.py`](./check_links.py) | Scan Markdown files for broken relative links | `python scripts/check_links.py .` |

## Running Tests

```bash
python -m unittest discover -s tests -v
```
