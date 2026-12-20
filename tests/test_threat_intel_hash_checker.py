import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))

import threat_intel_hash_checker


class TestThreatIntelHashChecker(unittest.TestCase):
    def test_hashes_match_hashlib(self):
        payload = b'security-telemetry-sample'
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(payload)
            tmp_path = Path(tmp.name)
        try:
            self.assertEqual(
                threat_intel_hash_checker.calculate_sha256(str(tmp_path)),
                hashlib.sha256(payload).hexdigest(),
            )
            self.assertEqual(
                threat_intel_hash_checker.calculate_hash(str(tmp_path), 'sha1'),
                hashlib.sha1(payload).hexdigest(),
            )
            self.assertEqual(
                threat_intel_hash_checker.calculate_hash(str(tmp_path), 'md5'),
                hashlib.md5(payload).hexdigest(),
            )
        finally:
            tmp_path.unlink(missing_ok=True)

    def test_rejects_unsupported_algorithm(self):
        with self.assertRaises(ValueError):
            threat_intel_hash_checker.calculate_hash('unused', 'sha999')

    def test_cli_returns_nonzero_for_missing_file(self):
        self.assertEqual(threat_intel_hash_checker.main(['definitely_missing_file.bin']), 1)


if __name__ == '__main__':
    unittest.main()
