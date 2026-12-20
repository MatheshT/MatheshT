import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))

import ioc_defanger


class TestIocDefanger(unittest.TestCase):
    def test_defang_https_and_dots(self):
        self.assertEqual(
            ioc_defanger.defang_ioc('https://evil.example.com/payload.exe'),
            'hxxps://evil[.]example[.]com/payload[.]exe',
        )

    def test_defang_is_idempotent(self):
        already = 'hxxp://bad[.]example[.]test/a[.]bin'
        self.assertEqual(ioc_defanger.defang_ioc(already), already)

    def test_defang_ipv4_and_case_insensitive_scheme(self):
        self.assertEqual(
            ioc_defanger.defang_ioc('HTTP://192.0.2.42'),
            'hxxp://192[.]0[.]2[.]42',
        )

    def test_refang_restores_url(self):
        self.assertEqual(
            ioc_defanger.refang_ioc('hxxps://evil[.]example[.]com/a[.]exe'),
            'https://evil.example.com/a.exe',
        )


if __name__ == '__main__':
    unittest.main()
