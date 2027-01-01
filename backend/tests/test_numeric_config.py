import unittest
from unittest.mock import patch
from app.config import _float_env

class NumericConfigTests(unittest.TestCase):
    def test_nonfinite_retry_and_sampling_values_use_default(self):
        for raw in ("nan", "NaN", "inf", "-inf", "-1", "invalid"):
            with self.subTest(raw=raw), patch.dict("os.environ", {"CONFIG_TEST_FLOAT": raw}):
                self.assertEqual(_float_env("CONFIG_TEST_FLOAT", 1.0), 1.0)
        for raw in ("0", "0.5", "10"):
            with patch.dict("os.environ", {"CONFIG_TEST_FLOAT": raw}):
                self.assertEqual(_float_env("CONFIG_TEST_FLOAT", 1.0), float(raw))
