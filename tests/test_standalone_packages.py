from __future__ import annotations

from pathlib import Path
import ast
import unittest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source"
SETUP = ROOT / "delivery" / "standalone" / "setup"


class StandalonePackageTests(unittest.TestCase):
    def test_three_independent_entries_exist(self) -> None:
        for name in ("xiaomi_main.py", "t1_main.py", "v60_main.py"):
            self.assertTrue((SOURCE / "standalone" / name).is_file(), name)

    def test_standalone_entries_share_synchronized_version(self) -> None:
        versions: dict[str, str] = {}
        for name in ("xiaomi_main.py", "t1_main.py", "v60_main.py"):
            tree = ast.parse((SOURCE / "standalone" / name).read_text(encoding="utf-8"), filename=name)
            for node in tree.body:
                if (
                    isinstance(node, ast.Assign)
                    and len(node.targets) == 1
                    and isinstance(node.targets[0], ast.Name)
                    and node.targets[0].id == "APP_VERSION"
                    and isinstance(node.value, ast.Constant)
                    and isinstance(node.value.value, str)
                ):
                    versions[name] = node.value.value
        self.assertEqual(len(versions), 3, versions)
        self.assertEqual(len(set(versions.values())), 1, versions)

    def test_t1_and_v60_enable_native_audio(self) -> None:
        for name in ("t1_main.py", "v60_main.py"):
            text = (SOURCE / "standalone" / name).read_text(encoding="utf-8")
            self.assertIn('REMOTE_BRIDGE_AUDIO_TRANSPORT", "native"', text)
            self.assertNotIn("VB-CABLE", text)

    def test_xiaomi_owns_a_separate_config_and_runtime_root(self) -> None:
        text = (SOURCE / "standalone" / "xiaomi_main.py").read_text(encoding="utf-8")
        self.assertIn('REMOTE_BRIDGE_XIAOMI_APP_ID", APP_ID', text)
        self.assertIn('REMOTE_BRIDGE_XIAOMI_RUNTIME_ID", APP_ID', text)
        self.assertNotIn("from bridges.t1", text)
        self.assertNotIn("from bridges.hanvon", text)

    def test_specs_do_not_cross_ship_other_hardware_bridges(self) -> None:
        expected = {
            "XiaomiRemoteBridge.spec": ('"bridges.t1"', '"bridges.hanvon"'),
            "T1RemoteBridge.spec": ('"bridges.xiaomi"', '"bridges.hanvon"'),
            "V60PenBridge.spec": ('"bridges.xiaomi"', '"bridges.t1"'),
        }
        for spec_name, exclusions in expected.items():
            text = (SOURCE / spec_name).read_text(encoding="utf-8")
            for exclusion in exclusions:
                self.assertIn(exclusion, text, spec_name)

    def test_pyinstaller_specs_are_valid_python(self) -> None:
        for spec_name in (
            "RemoteBridgeHub.spec",
            "XiaomiRemoteBridge.spec",
            "T1RemoteBridge.spec",
            "V60PenBridge.spec",
        ):
            text = (SOURCE / spec_name).read_text(encoding="utf-8")
            ast.parse(text, filename=spec_name)

    def test_xiaomi_bundle_requires_winrt_foundation(self) -> None:
        requirements = (ROOT / "requirements.txt").read_text(encoding="utf-8")
        spec = (SOURCE / "XiaomiRemoteBridge.spec").read_text(encoding="utf-8")
        self.assertIn("winrt-Windows.Foundation==3.2.1", requirements)
        self.assertIn("winrt-Windows.Foundation.Collections==3.2.1", requirements)
        self.assertIn('"winrt.windows.foundation"', spec)
        self.assertIn('"winrt.windows.foundation.collections"', spec)

    def test_specs_exclude_licensing_and_protection_modules(self) -> None:
        for spec_name in (
            "XiaomiRemoteBridge.spec",
            "T1RemoteBridge.spec",
            "V60PenBridge.spec",
        ):
            text = (SOURCE / spec_name).read_text(encoding="utf-8")
            self.assertIn('"licensing"', text, spec_name)
            self.assertIn('"customer_license"', text, spec_name)

        build_script = (ROOT / "delivery" / "build-standalone-packages.ps1").read_text(
            encoding="utf-8"
        )
        for marker in ("customer_(entry|license)", "licensing", "hardened", "nuitka"):
            self.assertIn(marker, build_script)

    @unittest.skipUnless(SETUP.is_dir(), "standalone installer sources are not staged")
    def test_only_xiaomi_installer_contains_vb_cable(self) -> None:
        common = (SETUP / "StandaloneBridgeSetup.common.iss").read_text(encoding="utf-8")
        self.assertIn('#if ProductKind == "xiaomi"', common)
        self.assertIn("VBCABLE_Driver_Pack45.zip", common)
        for name in ("readme-t1.txt", "readme-v60.txt"):
            text = (SETUP / name).read_text(encoding="utf-8")
            self.assertIn("不需要 VB-CABLE", text)

    @unittest.skipUnless(SETUP.is_dir(), "standalone installer sources are not staged")
    def test_customer_docs_explicitly_exclude_input_method_and_speech_recognition(self) -> None:
        for name in ("readme-xiaomi.txt", "readme-t1.txt", "readme-v60.txt"):
            text = (SETUP / name).read_text(encoding="utf-8")
            self.assertIn("不包含", text)
            self.assertIn("输入法", text)
            self.assertIn("语音识别", text)

    def test_xiaomi_settings_height_reserves_footer_controls(self) -> None:
        text = (SOURCE / "bridges" / "xiaomi" / "xiaomi_settings.py").read_text(
            encoding="utf-8"
        )
        self.assertIn('self.root.geometry("1240x960")', text)
        self.assertIn("self.root.minsize(1235, 940)", text)

    def test_xiaomi_bundle_includes_the_calibrated_remote_photo(self) -> None:
        photo = SOURCE / "bridges" / "xiaomi" / "assets" / "xiaomi-bluetooth-remote-2-pro-front.png"
        settings = (SOURCE / "bridges" / "xiaomi" / "xiaomi_settings.py").read_text(
            encoding="utf-8"
        )
        spec = (SOURCE / "XiaomiRemoteBridge.spec").read_text(encoding="utf-8")
        self.assertTrue(photo.is_file())
        self.assertIn('"xiaomi-bluetooth-remote-2-pro-front.png"', settings)
        self.assertIn("REMOTE_CROP = (0, 0, 508, 1030)", settings)
        self.assertIn('remote_photo = assets / "xiaomi-bluetooth-remote-2-pro-front.png"', spec)
        self.assertIn('(str(remote_photo), "bridges/xiaomi/assets")', spec)

    def test_xiaomi_footer_reserves_a_dedicated_action_area(self) -> None:
        text = (SOURCE / "bridges" / "xiaomi" / "xiaomi_settings.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("footer.grid_columnconfigure(0, weight=1)", text)
        self.assertIn("footer_actions = tk.Frame(footer, bg=BG)", text)
        self.assertIn('footer_actions.grid(row=0, column=1, sticky="e")', text)
        self.assertIn("wraplength=620", text)

    def test_installer_stop_script_avoids_constrained_language_method_calls(self) -> None:
        text = (SETUP / "stop-product.ps1").read_text(encoding="utf-8")
        self.assertNotIn("[IO.Path]::", text)
        self.assertNotIn(".StartsWith(", text)
        self.assertIn('$_.ExecutablePath -like "$root*"', text)

    def test_v60_fix_filters_injected_keyboard_edges(self) -> None:
        text = (SOURCE / "bridges" / "physical_hotkey_monitor.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("LLKHF_INJECTED", text)
        self.assertIn("This monitor never suppresses", text)


if __name__ == "__main__":
    unittest.main()
