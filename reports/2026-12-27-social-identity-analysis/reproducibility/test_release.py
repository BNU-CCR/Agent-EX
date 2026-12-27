import unittest
from pathlib import Path
import subprocess
import sys

class Release(unittest.TestCase):
    def test_report_integrity(self):
        check=Path(__file__).with_name('check.py')
        self.assertTrue(check.is_file())
        p=subprocess.run([sys.executable,'-B',str(check)],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertIn('138 views verified',p.stdout)
    def test_figure_pairs(self):
        root=Path(__file__).resolve().parents[1]/'figures'
        self.assertEqual(len(list(root.glob('*.svg'))),9)
        self.assertTrue((root/'09-bridge.svg').exists())
        for f in root.glob('*.svg'):
            self.assertTrue(f.with_suffix('.png').is_file())
