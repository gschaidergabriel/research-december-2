"""Tests for the room module."""
import json
import os
import sys
import tempfile
import threading
import time
from unittest.mock import MagicMock

import pytest

# Set up test environment BEFORE importing room
os.environ["LAB_OUT"] = tempfile.mkdtemp(prefix="lab-test-room-")
os.environ["LAB_STUB"] = "1"

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))

# Mock registry before importing room (registry depends on external smallH package)
mock_registry = MagicMock()
mock_registry.REPO = os.environ["LAB_OUT"]
mock_registry._load.return_value = {"experts": {}, "models": {}}
sys.modules["registry"] = mock_registry

import room

# Now import experts (doesn't depend on registry)
import experts


class TestRoom:
    """Test the room module functionality."""

    def setup_method(self):
        """Reset room state before each test."""
        # Clear the JSONL file
        if os.path.exists(room.JSONL_PATH):
            os.remove(room.JSONL_PATH)
        if os.path.exists(room.README_PATH):
            os.remove(room.README_PATH)
        if os.path.exists(room.ROOM_MD_PATH):
            os.remove(room.ROOM_MD_PATH)
        if os.path.exists(room.STATUS_PATH):
            os.remove(room.STATUS_PATH)
        # Reset message ID counter
        room._MSG_ID = 0
        # Ensure room directory exists
        os.makedirs(room.ROOM_DIR, exist_ok=True)

    def test_say_creates_message_with_id(self):
        """say() should create a message with auto-incrementing ID."""
        id1 = room.say("01-cybernetics", "// module test\nfn hello() { return 42 }")
        id2 = room.say("02-robotics", "// module test\nfn world() { return 24 }")

        assert id1 == 1
        assert id2 == 2

    def test_say_writes_to_jsonl(self):
        """say() should append to ROOM.jsonl."""
        room.say("01-cybernetics", "// hypothesis: test works")

        msgs = room.all_messages()
        assert len(msgs) == 1
        msg = msgs[0]
        assert msg["id"] == 1
        assert msg["from"] == "01-cybernetics"
        assert msg["kind"] == "clay"
        assert "// hypothesis: test works" in msg["clay"]
        assert "ts" in msg
        assert msg["to"] == []

    def test_say_with_to_field(self):
        """say() should accept 'to' parameter."""
        room.say("01-cybernetics", "// comment", to="02-robotics")

        msgs = room.all_messages()
        assert msgs[0]["to"] == ["02-robotics"]

    def test_say_with_to_list(self):
        """say() should accept list for 'to' parameter."""
        room.say("01-cybernetics", "// broadcast", to=["02-robotics", "03-sensor-fusion"])

        msgs = room.all_messages()
        assert msgs[0]["to"] == ["02-robotics", "03-sensor-fusion"]

    def test_say_with_re_field(self):
        """say() should accept 're' (reference) parameter."""
        room.say("01-cybernetics", "// reply", re="msg-123")

        msgs = room.all_messages()
        assert msgs[0]["re"] == "msg-123"

    def test_say_with_model_field(self):
        """say() should accept 'model' parameter."""
        room.say("01-cybernetics", "// test", model="nvidia/nemotron-3-ultra-550b-a55b")

        msgs = room.all_messages()
        assert msgs[0]["model"] == "nvidia/nemotron-3-ultra-550b-a55b"

    def test_say_with_kind_field(self):
        """say() should accept 'kind' parameter (default 'clay')."""
        room.say("moderator", "// system message", kind="system")

        msgs = room.all_messages()
        assert msgs[0]["kind"] == "system"

    def test_say_returns_none_for_empty_clay(self):
        """say() should return None for empty clay content."""
        result = room.say("01-cybernetics", "")
        assert result is None

        result = room.say("01-cybernetics", "   ")
        assert result is None

    def test_render_creates_readme_and_room_md(self):
        """render() should generate README.md and ROOM.md."""
        room.say("01-cybernetics", "// module test\nfn main() { return 1 }")
        room.say("02-robotics", "// hypothesis: it works")

        room.render()

        assert os.path.exists(room.README_PATH)
        assert os.path.exists(room.ROOM_MD_PATH)

        readme = open(room.README_PATH).read()
        room_md = open(room.ROOM_MD_PATH).read()

        assert "Enter the Void" in readme
        assert "01 Cybernetics" in readme
        assert "02 Robotics" in readme
        assert "# Room transcript" in room_md

    def test_render_shows_latest_60_in_readme(self):
        """README should show only latest 60 messages."""
        for i in range(65):
            room.say("01-cybernetics", "// msg %d" % i)

        room.render()

        readme = open(room.README_PATH).read()
        # Should show "Latest 60 of 65 messages"
        assert "Latest 60 of 65 messages" in readme

    def test_recent_returns_last_n_messages(self):
        """recent(n) should return last n messages."""
        for i in range(10):
            room.say("01-cybernetics", "// msg %d" % i)

        recent_msgs = room.recent(3)
        assert len(recent_msgs) == 3
        assert recent_msgs[0]["clay"] == "// msg 7"
        assert recent_msgs[1]["clay"] == "// msg 8"
        assert recent_msgs[2]["clay"] == "// msg 9"

    def test_all_messages_returns_all(self):
        """all_messages() should return all messages."""
        for i in range(5):
            room.say("01-cybernetics", "// msg %d" % i)

        all_msgs = room.all_messages()
        assert len(all_msgs) == 5

    def test_status_updates_status_file_and_rerenders(self):
        """status() should update status.txt and re-render."""
        room.status("running phase 1")

        assert os.path.exists(room.STATUS_PATH)
        assert open(room.STATUS_PATH).read().strip() == "running phase 1"

        readme = open(room.README_PATH).read()
        assert "running phase 1" in readme

    def test_thread_safety_concurrent_says(self):
        """Concurrent say() calls should not corrupt JSONL."""
        def writer(expert_id, count):
            for i in range(count):
                room.say(expert_id, "// msg %d from %s" % (i, expert_id))
                time.sleep(0.001)

        threads = [
            threading.Thread(target=writer, args=("01-cybernetics", 20)),
            threading.Thread(target=writer, args=("02-robotics", 20)),
            threading.Thread(target=writer, args=("03-sensor-fusion", 20)),
        ]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        msgs = room.all_messages()
        assert len(msgs) == 60
        # All IDs should be unique
        ids = [m["id"] for m in msgs]
        assert len(set(ids)) == 60
        # IDs should be 1..60
        assert sorted(ids) == list(range(1, 61))

    def test_lab_out_redirects_outputs(self):
        """LAB_OUT should control where room files are written."""
        # The test setup already sets LAB_OUT to a temp dir
        # Verify files are created under LAB_OUT
        room.say("01-cybernetics", "// test")
        room.render()

        assert room.JSONL_PATH.startswith(os.environ["LAB_OUT"])
        assert room.README_PATH.startswith(os.environ["LAB_OUT"])
        assert room.ROOM_MD_PATH.startswith(os.environ["LAB_OUT"])
        assert room.STATUS_PATH.startswith(os.environ["LAB_OUT"])

    def test_message_structure_matches_spec(self):
        """Message should have all required fields per spec: id, ts, from, to, re, clay, kind."""
        room.say("01-cybernetics", "// module test\ninvariant x > 0", to="02-robotics", re="msg-1", model="test-model", kind="clay")

        msgs = room.all_messages()
        msg = msgs[0]

        required_fields = {"id", "ts", "from", "to", "re", "clay", "kind"}
        assert required_fields.issubset(msg.keys())
        assert msg["id"] == 1
        assert msg["from"] == "01-cybernetics"
        assert msg["to"] == ["02-robotics"]
        assert msg["re"] == "msg-1"
        assert msg["model"] == "test-model"
        assert msg["kind"] == "clay"
        assert "invariant x > 0" in msg["clay"]

    def test_chat_of_extracts_chat_section(self):
        """chat_of() should extract CHAT: section from text."""
        text = "Some preamble\nCHAT: This is the chat content\nMore text"
        assert room.chat_of(text) == "This is the chat content"

        # No CHAT section
        assert room.chat_of("No chat here") == ""

        # With fallback
        assert room.chat_of("No chat here", "fallback") == "fallback"

    def test_format_message_handles_moderator(self):
        """_format_message should handle moderator correctly."""
        msg = {"ts": "2026-12-01 12:34:56", "from": "moderator", "to": [], "clay": "// system notice"}
        formatted = room._format_message(msg)
        assert "Moderator" in formatted
        assert "12:34" in formatted

    def test_team_table_in_readme(self):
        """README should include the team table."""
        room.say("01-cybernetics", "// test")
        room.render()

        readme = open(room.README_PATH).read()
        assert "<details><summary>Team</summary>" in readme
        assert "Cybernetics" in readme
        assert "Robotics" in readme


if __name__ == "__main__":
    pytest.main([__file__, "-v"])