# Unit Tests

Stdlib `unittest` suites covering every Python utility in [`../scripts/`](../scripts/).

## Run All Tests

```bash
python -m unittest discover -s tests -v
```

## Suites
- [`test_ioc_defanger.py`](./test_ioc_defanger.py)
- [`test_sigma_rule_validator.py`](./test_sigma_rule_validator.py)
- [`test_validate_wazuh_xml.py`](./test_validate_wazuh_xml.py)
- [`test_wazuh_event_parser.py`](./test_wazuh_event_parser.py)
- [`test_threat_intel_hash_checker.py`](./test_threat_intel_hash_checker.py)
- [`test_pcap_flow_analyzer.py`](./test_pcap_flow_analyzer.py)
- [`test_check_links.py`](./test_check_links.py)
