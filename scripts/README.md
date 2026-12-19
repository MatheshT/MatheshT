# Defensive Tooling Scripts

Stdlib-only Python 3 utilities supporting SOC alert triage, IOC handling, detection engineering, hashing, and capture validation.

| Script | Purpose | Example |
| :--- | :--- | :--- |
| [`ioc_defanger.py`](./ioc_defanger.py) | Defang or refang URLs, domains, and IPs without double-defanging | `python scripts/ioc_defanger.py "https://example.com"` |
| [`sigma_rule_validator.py`](./sigma_rule_validator.py) | Validate Sigma YAML required keys, UUID `id`, `status`, `level`, and `detection.condition` | `python scripts/sigma_rule_validator.py docs/detection-engineering/sigma_rules_for_privilege_escalation.yml` |
| [`wazuh_event_parser.py`](./wazuh_event_parser.py) | Parse Wazuh JSONL alerts and filter by minimum rule level | `python scripts/wazuh_event_parser.py alerts.jsonl --min-level 10` |
| [`threat_intel_hash_checker.py`](./threat_intel_hash_checker.py) | Compute `sha256`, `sha1`, or `md5` hashes for IOC lookups | `python scripts/threat_intel_hash_checker.py --algo sha256 README.md` |
| [`pcap_flow_analyzer.py`](./pcap_flow_analyzer.py) | Verify PCAP/PCAPNG magic bytes, endianness, and timestamp precision | `python scripts/pcap_flow_analyzer.py capture.pcap` |
