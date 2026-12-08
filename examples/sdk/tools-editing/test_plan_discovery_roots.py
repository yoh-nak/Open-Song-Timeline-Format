"""Exercise draft search-root planning with synthetic inputs for each platform."""

import unittest

from plan_discovery_roots import plan_roots


def expected(*entries):
    return [{"source": source, "path": path} for source, path in entries]


class SearchRootTests(unittest.TestCase):
    def test_windows_uses_resolved_known_folders(self):
        roots = plan_roots("windows", local_app_data=r"C:\Profiles\Local", program_data=r"D:\Shared Data",
                           additional=(r"C:\profiles\local\OSTF\Tools", r"E:\Tools", r"C:relative", r"\rooted"))
        self.assertEqual(roots, expected(
            ("user", r"C:\Profiles\Local\OSTF\Tools"),
            ("additional", r"E:\Tools"),
            ("system", r"D:\Shared Data\OSTF\Tools"),
        ))

    def test_macos_preserves_user_registration_order(self):
        roots = plan_roots("macos", home="/Users/demo",
                           additional=("/Volumes/Work/Tools", "/opt/tools", "/Volumes/Work/Tools"))
        self.assertEqual(roots, expected(
            ("user", "/Users/demo/Library/Application Support/OSTF/Tools"),
            ("additional", "/Volumes/Work/Tools"),
            ("additional", "/opt/tools"),
            ("system", "/Library/Application Support/OSTF/Tools"),
        ))

    def test_linux_empty_xdg_values_use_defaults(self):
        self.assertEqual(plan_roots("linux", home="/home/demo"), expected(
            ("user", "/home/demo/.local/share/ostf/tools"),
            ("system", "/usr/local/share/ostf/tools"),
            ("system", "/usr/share/ostf/tools"),
        ))

    def test_linux_respects_xdg_order_and_ignores_relative_elements(self):
        roots = plan_roots("linux", home="/home/demo", xdg_data_home="/data/demo",
                           xdg_data_dirs=":/opt/shared:relative:/opt/second:/opt/shared:",
                           additional=("/elsewhere/tools", "/opt/shared/ostf/tools"))
        self.assertEqual(roots, expected(
            ("user", "/data/demo/ostf/tools"),
            ("additional", "/elsewhere/tools"),
            ("additional", "/opt/shared/ostf/tools"),
            ("system", "/opt/second/ostf/tools"),
        ))

    def test_missing_or_relative_platform_roots_do_not_use_current_directory(self):
        self.assertEqual(plan_roots("windows"), [])
        self.assertEqual(plan_roots("linux", home="/home/demo", xdg_data_home="local", xdg_data_dirs="shared"), [])
        self.assertEqual(plan_roots("macos"), expected(("system", "/Library/Application Support/OSTF/Tools")))


if __name__ == "__main__":
    unittest.main()
