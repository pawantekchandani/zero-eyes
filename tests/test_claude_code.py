import importlib.util
import json
import os
import tempfile
import unittest

HOOK = os.path.join(os.path.dirname(__file__), "..", "integrations",
                    "claude-code", "zero-eyes-stop.py")
spec = importlib.util.spec_from_file_location("zero_eyes_stop", HOOK)
hook = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hook)


def title(text):
    return {"type": "custom-title", "customTitle": text}


def skill(name):
    return {"type": "assistant", "message": {"content": [
        {"type": "tool_use", "name": "Skill", "input": {"skill": name}}]}}


class SpeaksTest(unittest.TestCase):
    def speaks(self, entries, **block):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "session.jsonl")
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(json.dumps(e) + "\n" for e in entries)
            return hook.speaks({"transcript_path": path}, block)

    def test_deny_by_title_before_any_skill(self):
        block = {"mode": "deny", "skills": ["gate"], "titles": ["Code gate"]}
        self.assertFalse(self.speaks([title("Code gate RS-1")], **block))
        self.assertTrue(self.speaks([title("Fix the Code gate")], **block))
        self.assertTrue(self.speaks([], **block))

    def test_latest_title_wins(self):
        entries = [title("Code gate RS-1"), title("Manager")]
        self.assertTrue(self.speaks(entries, mode="deny", titles=["Code gate"]))

    def test_deny_by_skill_still_works(self):
        block = {"mode": "deny", "skills": ["gate"], "titles": ["Code gate"]}
        self.assertFalse(self.speaks([title("Other"), skill("gate")], **block))

    def test_allow_by_title(self):
        block = {"mode": "allow", "titles": ["Manager"]}
        self.assertTrue(self.speaks([title("Manager")], **block))
        self.assertFalse(self.speaks([title("Other")], **block))

    def test_empty_title_does_not_match_everything(self):
        self.assertTrue(self.speaks([title("Other")], mode="deny", titles=[""]))


if __name__ == "__main__":
    unittest.main()
