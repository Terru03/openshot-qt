"""Tests for validation of saved preview optimization measurements."""

import unittest

from classes.auto_optimize import MEASUREMENT_VERSION, machine_id, valid_measurement


class MeasurementTests(unittest.TestCase):
    def test_out_of_range_integer_is_ignored(self):
        source = {"size": 20, "mtime_ns": 10}
        sample = {"version": MEASUREMENT_VERSION, "machine": machine_id(),
                  "source": source, "frame": 1, "frame_ms": 10 ** 400}
        self.assertFalse(valid_measurement(sample, source))
        sample["frame_ms"] = 200
        self.assertTrue(valid_measurement(sample, source))
