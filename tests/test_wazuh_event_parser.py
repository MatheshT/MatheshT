import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))

import wazuh_event_parser


class TestWazuhEventParser(unittest.TestCase):
    def test_parse_valid_alert(self):
        line = json.dumps({'rule': {'id': '100201', 'level': 12, 'description': 'LSASS read'}, 'agent': {'name': 'win-01'}})
        self.assertEqual(wazuh_event_parser.parse_alert(line), ('100201', 12))
        details = wazuh_event_parser.parse_alert_details(line)
        self.assertEqual(details['agent'], 'win-01')
        self.assertEqual(details['description'], 'LSASS read')

    def test_handles_malformed_json_and_non_dict_fields(self):
        self.assertEqual(wazuh_event_parser.parse_alert('{bad json'), (None, None))
        self.assertEqual(wazuh_event_parser.parse_alert('["list"]'), (None, None))
        self.assertEqual(wazuh_event_parser.parse_alert('{"rule": null}'), (None, None))
        self.assertIsNone(wazuh_event_parser.parse_alert_details('12345'))

    def test_handles_missing_agent_gracefully(self):
        details = wazuh_event_parser.parse_alert_details('{"rule": {"id": "5712", "level": 10}, "agent": null}')
        self.assertEqual(details['rule_id'], '5712')
        self.assertIsNone(details['agent'])


if __name__ == '__main__':
    unittest.main()
