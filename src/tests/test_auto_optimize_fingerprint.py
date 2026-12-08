"""Tests for preview optimization source fingerprints."""

import tempfile
import unittest
from pathlib import Path

from classes.auto_optimize import source_fingerprint


class SourceFingerprintTests(unittest.TestCase):
    def test_only_regular_files_have_a_fingerprint(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertIsNone(source_fingerprint(root))
            self.assertIsNone(source_fingerprint(root / "missing.mp4"))
            video = root / "example.mp4"
            video.write_bytes(b"fixture")
            self.assertEqual(source_fingerprint(video)["size"], 7)
