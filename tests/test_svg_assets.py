import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestSvgAssets(unittest.TestCase):
    """Verify SVG integrity, XSS hygiene, and README asset references."""

    def test_all_svgs_are_valid_xml_and_safe(self):
        svg_files = sorted(REPO_ROOT.glob('*.svg'))
        self.assertGreater(len(svg_files), 0)
        unsafe_pattern = re.compile(r'<\s*script\b|javascript:|on\w+\s*=', re.IGNORECASE)
        for svg_path in svg_files:
            content = svg_path.read_text(encoding='utf-8')
            ET.fromstring(content)
            self.assertIsNone(
                unsafe_pattern.search(content),
                f'Unsafe script or event handler found in {svg_path.name}',
            )

    def test_readme_local_svg_references_exist(self):
        readme = (REPO_ROOT / 'README.md').read_text(encoding='utf-8')
        refs = re.findall(r'src="\.\/([^"]+\.svg)"', readme)
        self.assertGreater(len(refs), 0)
        for ref in refs:
            self.assertTrue((REPO_ROOT / ref).is_file(), f'Missing SVG referenced in README: {ref}')


if __name__ == '__main__':
    unittest.main()
