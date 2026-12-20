import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / 'scripts'))

import check_links


class TestCheckLinks(unittest.TestCase):
    def test_repo_has_no_broken_relative_links(self):
        self.assertEqual(check_links.find_broken_links(REPO_ROOT), [])

    def test_detects_broken_and_ignores_external_links(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / 'exists.md').write_text('# OK\n', encoding='utf-8')
            (root / 'index.md').write_text(
                '[ok](./exists.md)\n'
                '[ext](https://example.com)\n'
                '[mail](mailto:test@example.com)\n'
                '[anchor](#section)\n'
                '[bad](./missing.md)\n',
                encoding='utf-8',
            )
            broken = check_links.find_broken_links(root)
            self.assertEqual(len(broken), 1)
            self.assertEqual(broken[0][1], './missing.md')


if __name__ == '__main__':
    unittest.main()
