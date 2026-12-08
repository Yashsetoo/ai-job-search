"""Guard the private storage instructions shown during onboarding."""
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


class OnboardingPrivacy(unittest.TestCase):
    def test_setup_uses_private_paths_before_section_updates(self):
        text = (ROOT / ".claude/commands/setup.md").read_text(encoding="utf-8")
        start = text.index("## Step 0:")
        section = text.index("If `$ARGUMENTS` contains", start)
        preflight = text[start:section]
        self.assertIn("All candidate-specific writes", preflight)
        self.assertIn("`.local/`", preflight)
        self.assertIn("Path A merges and section updates", preflight)

    def test_quick_starts_explain_local_profile_storage(self):
        for filename in ("README.md", "SETUP.md"):
            with self.subTest(filename=filename):
                text = (ROOT / filename).read_text(encoding="utf-8")
                section = text.split("Fork and clone", 1)[1].split("\n##", 1)[0]
                self.assertIn("gitignored", section)
                self.assertIn("`.local/`", section)
                self.assertIn("Migration steps", section)
