from __future__ import annotations

import importlib.util
import io
import json
import sqlite3
import stat
import sys
import tempfile
import unittest
from collections import Counter
from contextlib import redirect_stdout, redirect_stderr
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location(
    "mine_history", Path(__file__).resolve().parents[1] / "mine_history.py")
miner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(miner)


def codex_message(text):
    return {"type": "response_item", "timestamp": "2026-01-01T00:00:00Z",
            "payload": {"role": "user", "content": [{"type": "input_text", "text": text}]}}


def agy_message(text, source="USER_EXPLICIT", timestamp="2026-01-02T00:00:00Z"):
    return {"type": "USER_INPUT", "source": source, "status": "DONE",
            "created_at": timestamp, "step_index": 0, "content": text}


class MiningTests(unittest.TestCase):
    def setUp(self):
        store = tempfile.TemporaryDirectory()
        self.addCleanup(store.cleanup)
        self.agy_root = Path(store.name)
        agy_root = patch.object(miner, "AGY_ROOT", self.agy_root, create=True)
        agy_root.start()
        self.addCleanup(agy_root.stop)

    def agy_index(self, rows):
        db = sqlite3.connect(self.agy_root / "conversation_summaries.db")
        try:
            with db:
                db.execute("CREATE TABLE conversation_summaries (conversation_id TEXT, "
                           "workspace_uris TEXT, parent_conversation_id TEXT, "
                           "nesting_depth INTEGER, step_count INTEGER)")
                db.executemany("INSERT INTO conversation_summaries VALUES (?, ?, ?, ?, ?)", rows)
        finally:
            db.close()

    def agy_transcript(self, session, records, name="transcript_full.jsonl"):
        path = self.agy_root / "brain" / session / ".system_generated" / "logs" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(
            (line if isinstance(line, str) else json.dumps(line)) + "\n" for line in records))
        return path

    def test_short_human_correction_is_preserved(self):
        self.assertEqual(miner.classify("sai rồi"), ("prompt", "sai rồi"))
        self.assertEqual(miner.classify(""), ("noise", None))

    def test_injected_rulebook_without_directory_is_not_human_intent(self):
        injected = "# AGENTS.md instructions\n<INSTRUCTIONS>\nCheck the project rules.\n</INSTRUCTIONS>"
        self.assertEqual(miner.classify(injected), ("noise", None))
        self.assertEqual(miner.classify("Please update AGENTS.md for this project"),
                         ("prompt", "Please update AGENTS.md for this project"))

    def test_orchestrator_injected_worker_brief_is_not_human_intent(self):
        injected = "## Role\nYou are a judge.\n\n## Inputs (injected by the orchestrator)\n- item 1"
        self.assertEqual(miner.classify(injected), ("noise", None))

    def test_selection_eval_is_not_counted_as_a_developer_request(self):
        prompt = ("This is a skill-selection evaluation. Read the instructions of any installed "
                  "skills that apply to the request below, then briefly name the applicable workflows. "
                  "Do not carry out the request, inspect unrelated files, browse, edit, start processes, "
                  "or delegate. If no skill applies, answer directly without loading a skill.\n\n"
                  "Request:\nPlease fix this regression")
        for prefix in ("", "/plan "):
            with self.subTest(prefix=prefix):
                self.assertEqual(miner.classify(prefix + prompt), ("noise", None))
        real = "/plan Please fix this regression"
        self.assertEqual(miner.classify(real), ("prompt", real))

    def test_dedupe_preserves_projects_tails_and_provenance(self):
        common = "a" * 700
        def turn(cwd, text, line):
            return dict(cwd=cwd, text=text, ts="2026", path="session.jsonl",
                        session="session", line=line)
        result = miner.dedupe([
            turn("/one/app", common + "first", 1),
            turn("/one/app", common + "second", 2),
            turn("/two/app", common + "first", 3),
            turn("/one/app", common + "first", 4),
        ])
        self.assertEqual(len(result), 3)
        self.assertEqual([o["line"] for o in result[0]["occurrences"]], [1, 4])

    def test_archived_sessions_and_worker_exclusion(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            archive = root / "archived"
            archive.mkdir()
            (archive / "saved.jsonl").write_text(json.dumps(codex_message("please check the failure")) + "\n")
            worker = archive / "worker.jsonl"
            worker.write_text(json.dumps({"type": "session_meta", "payload": {
                "source": {"subagent": {"thread_spawn": {}}}}}) + "\n" +
                json.dumps(codex_message("worker instructions are not human intent")) + "\n")
            with patch.multiple(miner, CODEX_SESSIONS=root / "absent", CODEX_ARCHIVED=archive,
                                CLAUDE_PROJECTS=root / "claude", COWORK_DIRS=[]):
                turns, files = miner.collect("", 4000)
            self.assertEqual(files, 2)
            self.assertEqual(len(turns), 1)
            self.assertEqual(turns[0]["line"], 1)

    def test_malformed_and_unreadable_records_are_visible(self):
        with tempfile.TemporaryDirectory() as raw:
            path = Path(raw) / "session.jsonl"
            path.write_text("bad json\n[]\n" + json.dumps(codex_message("a real human request")) + "\n")
            errors = Counter()
            turns = list(miner.read_codex_jsonl(path, "", errors))
            self.assertEqual(errors["malformed_records"], 2)
            self.assertEqual(turns[0]["line"], 3)
            list(miner.read_codex_jsonl(path.with_name("missing"), "", errors))
            self.assertEqual(errors["unreadable_files"], 1)

    def test_agy_collects_root_turns_with_workspace_and_replay_references(self):
        project = '["file:///work/project%20one"]'
        self.agy_index([
            ("lead", project, "", 0, 3),
            ("resumed", project, "", 0, 1),
            ("worker", project, "lead", 1, 1),
        ])
        self.agy_transcript("lead", [agy_message("Only a duplicate export")], "transcript.jsonl")
        lead = self.agy_transcript("lead", [
            agy_message("Before the date floor", timestamp="2026-01-01T00:00:00Z"),
            agy_message("Machine-authored input", source="SYSTEM"),
            agy_message(
                "<USER_REQUEST>\nPlease check the workflow\n</USER_REQUEST>\n"
                "<ADDITIONAL_METADATA>\n<PLAN>Injected workspace context</PLAN>\n"
                "</ADDITIONAL_METADATA>\n"
                "<USER_SETTINGS_CHANGE>\nInjected settings\n</USER_SETTINGS_CHANGE>"),
        ])
        resumed = self.agy_transcript("resumed", [agy_message("Please  check the workflow")])
        self.agy_transcript("worker", [agy_message("Worker brief echoed as user input")])

        with patch.multiple(miner, CODEX_SESSIONS=self.agy_root / "active",
                            CODEX_ARCHIVED=self.agy_root / "archive",
                            CLAUDE_PROJECTS=self.agy_root / "claude", COWORK_DIRS=[]):
            floor = miner.parse_ts("2026-01-01")
            errors = Counter()
            turns, _ = miner.collect(floor, 4000, errors)

        self.assertEqual([turn["text"] for turn in turns], ["Please check the workflow"])
        self.assertEqual(turns[0]["cwd"], "/work/project one")
        self.assertEqual(turns[0]["source"], "agy")
        self.assertEqual([(o["session"], o["path"], o["line"]) for o in turns[0]["occurrences"]],
                         [("lead", str(lead), 3), ("resumed", str(resumed), 1)])
        self.assertFalse(errors)

    def test_agy_gaps_block_watermark_and_keep_digest_private(self):
        project = '["file:///work/fixture"]'
        self.agy_index([("lead", project, "", 0, 4), ("unexported", project, "", 0, 1)])
        self.agy_transcript("lead", [
            "invalid json", agy_message("Untimed input", timestamp=None),
            agy_message("Please correct the synthetic private workflow"),
        ])
        self.agy_transcript("unknown-origin", [agy_message("Unattributed prompt")])
        state = self.agy_root / "state" / "last-run.json"
        digest = self.agy_root / "digest.md"
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch.multiple(miner, STATE_FILE=state, CODEX_SESSIONS=self.agy_root / "active",
                            CODEX_ARCHIVED=self.agy_root / "archive",
                            CLAUDE_PROJECTS=self.agy_root / "claude", COWORK_DIRS=[]), \
             patch.object(sys, "argv", ["mine", "--full", "--commit", "--out", str(digest)]), \
             redirect_stdout(stdout), redirect_stderr(stderr):
            result = miner.main()

        text = digest.read_text()
        self.assertIn("Please correct the synthetic private workflow", text)
        self.assertNotIn("Untimed input", text)
        self.assertNotIn("Unattributed prompt", text)
        self.assertNotIn("synthetic private workflow", stdout.getvalue() + stderr.getvalue())
        self.assertEqual(stat.S_IMODE(digest.stat().st_mode), 0o600)
        self.assertEqual(result, 1)
        self.assertFalse(state.exists())
        header = text.splitlines()[1].removeprefix("<!-- scan ").removesuffix(" -->")
        self.assertEqual(json.loads(header)["scan_errors"], {
            "malformed_records": 2,
            "agy_incomplete_transcripts": 1,
            "agy_missing_transcripts": 1,
            "agy_missing_metadata": 1,
        })

    def test_unreadable_memory_is_visible(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            memory = root / "project" / "memory"
            memory.mkdir(parents=True)
            path = memory / "note.md"
            path.write_text("private memory")
            errors = Counter()
            real = Path.read_text

            def fail_read(self, *args, **kwargs):
                if self == path:
                    raise OSError("simulated read failure")
                return real(self, *args, **kwargs)

            with patch.object(miner, "CLAUDE_PROJECTS", root), \
                 patch.object(Path, "read_text", fail_read):
                self.assertEqual(miner.collect_memory("", errors), [])
            self.assertEqual(errors["unreadable_memory_files"], 1)

    def test_claude_whitespace_is_not_a_filter(self):
        with tempfile.TemporaryDirectory() as raw:
            path = Path(raw) / "session.jsonl"
            record = {"type": "user", "message": {"content": "please diagnose this failure"}}
            path.write_text(json.dumps(record).replace('"type": ', '"type":  ') + "\n")
            turns = list(miner.read_claude_jsonl(path, ""))
            self.assertEqual(len(turns), 1)
            self.assertEqual(turns[0]["line"], 1)

    def test_claude_notification_provenance_preserves_identical_human_text(self):
        with tempfile.TemporaryDirectory() as raw:
            path = Path(raw) / "session.jsonl"
            text = "Stop the background agent and inspect its partial result."
            records = [
                {"type": "user", "origin": {"kind": origin},
                 "message": {"content": text}}
                for origin in ("task-notification", "human")
            ]
            # Older stores do not always carry origin metadata.
            records.append({"type": "user", "message": {"content": "check again"}})
            path.write_text("\n".join(json.dumps(r) for r in records) + "\n")
            errors = Counter()
            turns = list(miner.read_claude_jsonl(path, "", errors))
            self.assertEqual([t["line"] for t in turns], [2, 3])
            self.assertEqual([t["text"] for t in turns], [text, "check again"])
            self.assertFalse(errors)

    def test_private_output_and_failed_scan_cannot_advance_watermark(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            state = root / "state" / "last-run.json"
            output = root / "digest.md"
            def failed_collect(floor, limit, errors):
                errors["malformed_records"] += 1
                return [], 1
            with patch.object(miner, "STATE_FILE", state), \
                 patch.object(miner, "collect", side_effect=failed_collect), \
                 patch.object(miner, "collect_memory", return_value=[]), \
                 patch.object(sys, "argv", ["mine", "--full", "--commit", "--out", str(output)]), \
                 redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(miner.main(), 1)
            self.assertFalse(state.exists())
            self.assertEqual(stat.S_IMODE(output.stat().st_mode), 0o600)
            self.assertIn("capped samples", output.read_text())
            with patch.object(miner, "STATE_FILE", state), \
                 patch.object(sys, "argv", ["mine", "--commit-reviewed", str(output)]), \
                 redirect_stderr(io.StringIO()):
                self.assertEqual(miner.main(), 1)
            self.assertFalse(state.exists())

    def test_memory_gap_cannot_advance_watermark(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            state = root / "state" / "last-run.json"
            output = root / "digest.md"
            def collect_ok(floor, limit, errors):
                return [], 0
            def memory_gap(floor, errors):
                errors["unreadable_memory_files"] += 1
                return []
            with patch.object(miner, "STATE_FILE", state), \
                 patch.object(miner, "collect", side_effect=collect_ok), \
                 patch.object(miner, "collect_memory", side_effect=memory_gap), \
                 patch.object(sys, "argv", ["mine", "--full", "--commit", "--out", str(output)]), \
                 redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(miner.main(), 1)
            self.assertFalse(state.exists())

    def test_state_symlink_is_rejected(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            state = root / "state" / "last-run.json"
            state.parent.mkdir()
            target = root / "target.json"
            target.write_text("{}")
            state.symlink_to(target)
            with patch.object(miner, "STATE_FILE", state), \
                 patch.object(miner, "collect", return_value=([], 0)), \
                 patch.object(miner, "collect_memory", return_value=[]), \
                 patch.object(sys, "argv", ["mine", "--full", "--commit", "--out", str(root / "digest.md")]):
                with self.assertRaises(RuntimeError):
                    miner.main()
            self.assertEqual(target.read_text(), "{}")

    def test_committed_state_is_private(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            state = root / "state" / "last-run.json"
            output = root / "digest.md"
            with patch.object(miner, "STATE_FILE", state), \
                 patch.object(miner, "collect", return_value=([], 0)), \
                 patch.object(miner, "collect_memory", return_value=[]), \
                 patch.object(sys, "argv", ["mine", "--full", "--commit", "--out", str(output)]), \
                 redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(miner.main(), 0)
            self.assertEqual(stat.S_IMODE(state.stat().st_mode), 0o600)

    def test_review_commit_leaves_new_arrivals_for_the_next_scan(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            state = root / "state" / "last-run.json"
            archive = root / "archive"
            archive.mkdir()
            reviewed = root / "reviewed.md"
            following = root / "following.md"
            with patch.multiple(miner, STATE_FILE=state, CODEX_SESSIONS=root / "active",
                                CODEX_ARCHIVED=archive, CLAUDE_PROJECTS=root / "claude",
                                COWORK_DIRS=[]), redirect_stdout(io.StringIO()):
                with patch.object(sys, "argv", ["mine", "--out", str(reviewed)]):
                    self.assertEqual(miner.main(), 0)
                message = codex_message("please review this new fixture session")
                message["timestamp"] = datetime.now(timezone(-timedelta(hours=5))).isoformat()
                (archive / "new.jsonl").write_text(json.dumps(message) + "\n")
                with patch.object(sys, "argv", ["mine", "--commit-reviewed", str(reviewed)]):
                    self.assertEqual(miner.main(), 0)
                with patch.object(sys, "argv", ["mine", "--out", str(following)]):
                    self.assertEqual(miner.main(), 0)
            self.assertIn("please review this new fixture session", following.read_text())
            self.assertEqual(json.loads(state.read_text())["runs"][-1]["digest"], str(reviewed))

    def test_explicit_floor_cannot_advance_past_an_unscanned_interval(self):
        with tempfile.TemporaryDirectory() as raw:
            root = Path(raw)
            state = root / "last-run.json"
            prior = {"watermark": "2025-01-01T00:00:00+00:00"}
            state.write_text(json.dumps(prior))
            reviewed = root / "partial.md"
            with patch.multiple(miner, STATE_FILE=state, CODEX_SESSIONS=root / "active",
                                CODEX_ARCHIVED=root / "archive", CLAUDE_PROJECTS=root / "claude",
                                COWORK_DIRS=[]), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                with patch.object(sys, "argv", ["mine", "--since", "2025-02-01", "--out", str(reviewed)]):
                    self.assertEqual(miner.main(), 0)
                for args in (["--commit-reviewed", str(reviewed)], ["--since", "2025-02-01", "--commit"]):
                    with self.subTest(args=args), patch.object(sys, "argv", ["mine", *args]):
                        self.assertEqual(miner.main(), 1)
                        self.assertEqual(json.loads(state.read_text()), prior)


if __name__ == "__main__":
    unittest.main()
