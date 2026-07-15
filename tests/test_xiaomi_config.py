import sys
from pathlib import Path
import unittest


SOURCE_ROOT = Path(__file__).resolve().parents[1] / "source"
if str(SOURCE_ROOT) not in sys.path:
    sys.path.insert(0, str(SOURCE_ROOT))

from bridges.xiaomi.xiaomi_config import (  # noqa: E402
    bluetooth_device_token,
    default_keys_config,
    normalize_bluetooth_address,
)


class XiaomiConfigTests(unittest.TestCase):
    def test_normalizes_supported_address_formats(self):
        self.assertEqual(
            normalize_bluetooth_address("aa-bb-cc-dd-ee-ff"),
            "AA:BB:CC:DD:EE:FF",
        )
        self.assertEqual(
            normalize_bluetooth_address("aabbccddeeff"),
            "AA:BB:CC:DD:EE:FF",
        )

    def test_rejects_missing_or_invalid_address(self):
        for value in ("", "AA:BB", "GG:BB:CC:DD:EE:FF"):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    normalize_bluetooth_address(value)

    def test_device_filter_is_derived_from_address(self):
        address = "AA:BB:CC:DD:EE:FF"
        self.assertEqual(bluetooth_device_token(address), "aabbccddeeff")
        self.assertEqual(
            default_keys_config(address)["device_match"], ["aabbccddeeff"]
        )
        self.assertEqual(default_keys_config()["device_match"], [])


if __name__ == "__main__":
    unittest.main()
