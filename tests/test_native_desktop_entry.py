"""Native Windows entry contract. No desktop, plugin, download or user profile required."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
ENTRY = ROOT / "desktop" / "Run_ModHunter.bat"
SCRIPT = ENTRY.read_text("ascii")


class NativeEntryContract(unittest.TestCase):
    def test_single_native_launch_and_no_bootstrap(self):
        package = json.loads((ENTRY.parent / "package.json").read_text("utf-8"))
        self.assertTrue(package["private"])
        self.assertEqual(package["scripts"]["start"], r".\Run_ModHunter.bat")
        self.assertNotIn("main", package)
        self.assertNotRegex(json.dumps(package).lower(), r'electron|dist:win|"(pre|post)(start|install)"')
        self.assertNotRegex(SCRIPT.lower(), r"\b(node|npm|npx|electron|curl|powershell|start|call)\b|%\*")
        self.assertIn(r'set "release=%~dp0..\native\target\release"', SCRIPT)
        self.assertEqual(SCRIPT.splitlines().count(r'"%release%\Modhunter.exe"'), 1)

    def test_native_names_match_verified_build_and_cli(self):
        desktop = (ROOT / "native/crates/modhunter-desktop/Cargo.toml").read_text("utf-8")
        self.assertRegex(desktop, r'\[\[bin\]\]\s+name\s*=\s*"Modhunter"')
        self.assertTrue((ROOT / "native/crates/modhunter-core/src/bin/modhunter-cli.rs").is_file())
        workflow = (ROOT / ".github/workflows/native-rust.yml").read_text("utf-8")
        for name in ("Modhunter.exe", "modhunter-cli.exe"):
            self.assertIn(f"native/target/release/{name}", workflow)
            self.assertIn(f"%release%\\{name}", SCRIPT)


@unittest.skipUnless(os.name == "nt", "uses Windows cmd.exe")
class NativeEntryWindows(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="Modhunter ! & (test) ")
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.profile = root / "profile"
        self.profile.mkdir()
        (self.profile / "prior-state").write_bytes(b"retain")
        self.desktop = root / "desktop"
        self.desktop.mkdir()
        shutil.copyfile(ENTRY, self.desktop / ENTRY.name)
        self.release = root / "native/target/release"
        self.release.mkdir(parents=True)
        self.marker = root / "native/Cargo.toml"
        self.marker.write_text("[workspace]\n", encoding="ascii")
        # Non-executable sentinels in the working folder and PATH must never win.
        for name in ("Modhunter.exe", "modhunter-cli.exe", "electron.exe"):
            (self.desktop / name).write_bytes(b"not an executable")

    def invoke(self, *args):
        env = {**os.environ, "PATH": str(self.desktop)}
        for var in ("APPDATA", "LOCALAPPDATA", "USERPROFILE", "HOME"):
            env[var] = str(self.profile)
        result = subprocess.run(
            [os.environ["COMSPEC"], "/d", "/q", "/c", ENTRY.name, *args],
            cwd=self.desktop, env=env,
            input=b"\r\n", capture_output=True, timeout=5,
        )

        self.assertEqual(list(self.profile.iterdir()), [self.profile / "prior-state"])
        self.assertEqual((self.profile / "prior-state").read_bytes(), b"retain")
        return result

    def check(self, source, desktop, cli):
        result = self.invoke("--check")
        self.assertEqual(result.returncode, 0 if source and desktop and cli else 1, result)
        self.assertEqual(result.stderr, b"")
        self.assertEqual(json.loads(result.stdout), {
            "mode": "presence-only", "source": source, "desktop": desktop,
            "cli": cli, "launched": False,
        })

    def test_missing_and_partial_pair_do_not_search_path(self):
        self.check(True, False, False)
        (self.release / "modhunter-cli.exe").write_bytes(b"placeholder")
        self.check(True, False, True)
        result = self.invoke()
        self.assertEqual(result.returncode, 1, result)
        self.assertIn(b"Modhunter-Rust-Windows.zip", result.stdout)
        self.assertIn(b"native\\README.md", result.stdout)
        self.assertIn(b"https://github.com/Herbertofury/Modhunter/releases/latest", result.stdout)

    def test_preflight_rejects_empty_files_and_identifies_local_pair(self):
        (self.release / "Modhunter.exe").touch()
        (self.release / "modhunter-cli.exe").touch()
        self.check(True, False, False)
        (self.release / "Modhunter.exe").write_bytes(b"placeholder")
        self.check(True, True, False)
        (self.release / "modhunter-cli.exe").write_bytes(b"placeholder")
        self.check(True, True, True)
        self.marker.unlink()
        self.check(False, True, True)

    def test_directories_are_not_executables(self):
        for name in ("Modhunter.exe", "modhunter-cli.exe"):
            (self.release / name).mkdir()
        self.check(True, False, False)

    def test_help_and_unknown_options_never_fall_through(self):
        result = self.invoke("--help")
        self.assertEqual(result.returncode, 0, result)
        self.assertIn(b"--check", result.stdout)
        for args in (("--install",), ("--check", "extra")):
            with self.subTest(args=args):
                result = self.invoke(*args)
                self.assertEqual(result.returncode, 2, result)
                self.assertIn(b"Usage:", result.stderr)


if __name__ == "__main__":
    unittest.main()
