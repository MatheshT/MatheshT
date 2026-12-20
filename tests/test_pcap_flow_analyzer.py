import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))

import pcap_flow_analyzer


class TestPcapFlowAnalyzer(unittest.TestCase):
    def _write_temp(self, data: bytes) -> Path:
        tmp = tempfile.NamedTemporaryFile(delete=False)
        tmp.write(data)
        tmp.close()
        return Path(tmp.name)

    def test_detects_pcap_and_pcapng_magic_bytes(self):
        pcap = self._write_temp(b'\xd4\xc3\xb2\xa1' + b'\x00' * 20)
        pcapng = self._write_temp(b'\x0a\x0d\x0d\x0a' + b'\x00' * 20)
        try:
            self.assertEqual(
                pcap_flow_analyzer.inspect_pcap_header(pcap),
                ('PCAP', 'little-endian', 'microsecond'),
            )
            self.assertEqual(pcap_flow_analyzer.analyze_flow(str(pcap)), 0)
            self.assertEqual(
                pcap_flow_analyzer.inspect_pcap_header(pcapng),
                ('PCAPNG', 'section-header', 'variable'),
            )
        finally:
            pcap.unlink(missing_ok=True)
            pcapng.unlink(missing_ok=True)

    def test_rejects_invalid_and_missing_files(self):
        not_pcap = self._write_temp(b'NOT_A_PCAP_FILE')
        try:
            self.assertEqual(pcap_flow_analyzer.analyze_flow(str(not_pcap)), 1)
        finally:
            not_pcap.unlink(missing_ok=True)
        self.assertEqual(pcap_flow_analyzer.analyze_flow('nonexistent_capture.pcap'), 2)


if __name__ == '__main__':
    unittest.main()
