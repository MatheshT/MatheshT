# Detection Engineering Artifacts

Custom SIEM detection rules, Sigma rules, MITRE ATT&CK mappings, and threat-intelligence enrichment pipelines.

- [MITRE ATT&CK Enterprise Mapping Matrix](./mitre_attack_enterprise_mapping.md)
- [VirusTotal Threat Telemetry Correlation Pipeline](./virustotal_correlation_pipeline.md)
- [Sigma Rule: Suspicious Token Elevation via Secondary Logon](./sigma_rules_for_privilege_escalation.yml) *(validated with [`sigma_rule_validator.py`](../../scripts/sigma_rule_validator.py))*
- [Wazuh Custom Detection Rules (LSASS Access)](./wazuh_custom_detection_rules.xml) *(validated with [`validate_wazuh_xml.py`](../../scripts/validate_wazuh_xml.py))*
