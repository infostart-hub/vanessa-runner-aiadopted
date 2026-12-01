import pathlib
import re
import unittest

HELPER = pathlib.Path(__file__).resolve().parents[2] / "tools" / "enterprise-window.ps1"


class WindowsHelperCliContractTest(unittest.TestCase):
    def test_enterprise_window_never_uses_encoded_command_or_base64_bootstrap(self):
        source = HELPER.read_text(encoding="utf-8")
        self.assertIsNone(
            re.search(r"(?i)-EncodedCommand\b|-enc\b|ToBase64String", source),
            "enterprise-window.ps1 must pass plain -File arguments instead of Base64 -EncodedCommand",
        )
        self.assertIn("function Format-RunHelperCommandLine", source)
        self.assertIn("-WindowStyle Hidden -File ", source)
        self.assertIn("owner-' + $Action + '.log'", source)


if __name__ == "__main__":
    unittest.main()
