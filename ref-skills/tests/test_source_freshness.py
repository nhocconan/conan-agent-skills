from __future__ import annotations

import importlib.util
import argparse
import contextlib
import io
import os
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

SPEC = importlib.util.spec_from_file_location(
    "refsync_freshness", Path(__file__).resolve().parents[1] / "refsync.py"
)
refsync = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = refsync
SPEC.loader.exec_module(refsync)


class SourceFreshnessTests(unittest.TestCase):
    def test_pin_does_not_mask_tracking_branch_drift(self):
        with TemporaryDirectory() as td:
            root = Path(td)
            pinned = root / "pinned.md"
            pinned.write_text("reviewed")
            branch = root / "branch.md"
            for secondary in (False, True):
                with self.subTest(secondary=secondary):
                    branch.write_text("changed")
                    fm = {"mode": "wrap", "source": f"local:{pinned}",
                          "fingerprint": refsync.sha256("reviewed")}
                    if secondary:
                        fm.update(secondary_source=f"local:{pinned}",
                                  secondary_tracking_source=f"local:{branch}",
                                  secondary_fingerprint=refsync.sha256("reviewed"))
                    else:
                        fm["tracking_source"] = f"local:{branch}"
                    with mock.patch.object(refsync, "ref_skills", return_value=[(root / "fixture", fm, "")]), \
                         mock.patch.object(refsync, "selected_profiles", return_value={"codex": "codex-dev"}), \
                         mock.patch.object(refsync, "read_loadout", return_value=["fixture"]), \
                         mock.patch.object(refsync, "cmd_loadout", return_value=0), \
                         contextlib.redirect_stdout(io.StringIO()):
                        args = argparse.Namespace(target="codex", profile="codex-dev")
                        self.assertEqual(refsync.cmd_status(args), 1)
                        branch.write_text("reviewed")
                        self.assertEqual(refsync.cmd_status(args), 0)

    def test_cached_fingerprint_cannot_hide_changed_or_unreachable_upstream(self):
        with TemporaryDirectory() as td:
            root = Path(td)
            cached = root / "vendor" / "fixture" / "SKILL.md"
            cached.parent.mkdir(parents=True)
            cached.write_text("reviewed version")
            mirror = root / "mirror"
            mirror.mkdir()
            remote = mirror / "SKILL.md"
            remote.write_text("new upstream version")
            source = "github:example/fixture@main:SKILL.md"
            fm = {"mode": "wrap", "source": source,
                  "fingerprint": refsync.sha256("reviewed version")}
            with mock.patch.dict(os.environ, {
                "CONAN_AGENT_VENDOR": str(root / "vendor"),
                "CONAN_AGENT_RAW_MIRROR": str(mirror),
            }), mock.patch.object(refsync, "ref_skills", return_value=[
                (root / "fixture", fm, "")
            ]), mock.patch.object(refsync, "selected_profiles", return_value={"codex": "codex-dev"}), \
                 mock.patch.object(refsync, "read_loadout", return_value=["fixture"]), \
                 mock.patch.object(refsync, "cmd_loadout", return_value=0), \
                 contextlib.redirect_stdout(io.StringIO()):
                args = argparse.Namespace(target="codex", profile="codex-dev")
                self.assertEqual(refsync.cmd_status(args), 1)
                remote.unlink()
                self.assertEqual(refsync.cmd_status(args), 1)
                remote.write_text("reviewed version")
                self.assertEqual(refsync.cmd_status(args), 0)
                self.assertEqual(cached.read_text(), "reviewed version")

    def test_drift_only_checks_all_refs_vendored_releases_and_skips_loadout(self):
        with TemporaryDirectory() as td:
            root = Path(td)
            pinned = root / "pinned.md"
            pinned.write_text("reviewed")
            fm = {"mode": "wrap", "source": f"local:{pinned}",
                  "fingerprint": refsync.sha256("reviewed")}
            loadout_mock = mock.MagicMock(return_value=1)
            with mock.patch.object(refsync, "ref_skills", return_value=[(root / "browser-wrap", fm, "")]), \
                 mock.patch.object(refsync, "vendored_sources", return_value=[("frontend-design/taste-skill", "2.5.1", "Leonxlnx/taste-skill")]), \
                 mock.patch.object(refsync, "read_upstreams", return_value={"impeccable": refsync.Upstream(name="impeccable", kind="npx")}), \
                 mock.patch.object(refsync, "latest_github_release", return_value="2.6.0"), \
                 mock.patch.object(refsync, "latest_npm_version", return_value="4.13.2"), \
                 mock.patch.object(refsync, "installed_keep_version", return_value="4.13.2"), \
                 mock.patch.object(refsync, "cmd_loadout", loadout_mock), \
                 contextlib.redirect_stdout(io.StringIO()):
                args = argparse.Namespace(target="claude", profile=None, drift_only=True, all_upstreams=False)
                # Newer vendored release fails drift-only even when REF.md matches.
                self.assertEqual(refsync.cmd_status(args), 1)
                self.assertFalse(loadout_mock.called)

            with mock.patch.object(refsync, "ref_skills", return_value=[(root / "browser-wrap", fm, "")]), \
                 mock.patch.object(refsync, "vendored_sources", return_value=[("frontend-design/taste-skill", "2.5.1", "Leonxlnx/taste-skill")]), \
                 mock.patch.object(refsync, "read_upstreams", return_value={"impeccable": refsync.Upstream(name="impeccable", kind="npx")}), \
                 mock.patch.object(refsync, "latest_github_release", return_value="2.5.1"), \
                 mock.patch.object(refsync, "latest_npm_version", return_value="4.13.2"), \
                 mock.patch.object(refsync, "installed_keep_version", return_value="4.8.0"), \
                 mock.patch.object(refsync, "cmd_loadout", loadout_mock), \
                 contextlib.redirect_stdout(io.StringIO()):
                args = argparse.Namespace(target="claude", profile=None, drift_only=True, all_upstreams=False)
                # Older local npx version is caught as drift.
                self.assertEqual(refsync.cmd_status(args), 1)

            with mock.patch.object(refsync, "ref_skills", return_value=[(root / "browser-wrap", fm, "")]), \
                 mock.patch.object(refsync, "vendored_sources", return_value=[("frontend-design/taste-skill", "2.5.1", "Leonxlnx/taste-skill")]), \
                 mock.patch.object(refsync, "read_upstreams", return_value={"impeccable": refsync.Upstream(name="impeccable", kind="npx")}), \
                 mock.patch.object(refsync, "latest_github_release", return_value="2.5.1"), \
                 mock.patch.object(refsync, "latest_npm_version", return_value="4.13.2"), \
                 mock.patch.object(refsync, "installed_keep_version", return_value=None), \
                 mock.patch.object(refsync, "cmd_loadout", loadout_mock), \
                 contextlib.redirect_stdout(io.StringIO()):
                args = argparse.Namespace(target="claude", profile=None, drift_only=True, all_upstreams=False)
                # Headless CI (npx not installed locally) stays green when all pinned versions match.
                self.assertEqual(refsync.cmd_status(args), 0)
