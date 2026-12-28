import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = os.path.join(ROOT, "skills")
sys.path.insert(0, os.path.join(SK, "robot-check"))
import check  # noqa: E402

KIND = list(check.limits())[0]


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as fh:
        return fh.read()


class Checks(unittest.TestCase):
    def ok(self, text, voice=None):
        return {n: good for n, good, _ in check.run(text, KIND, voice)}

    def test_clean_text_passes(self):
        self.assertTrue(all(self.ok("Free on Friday?").values()))

    def test_each_check_fails_alone(self):
        self.assertFalse(self.ok("It broke \u2014 twice.")["Dashes"])
        self.assertFalse(self.ok("We leverage it.")["Stock words"])
        self.assertFalse(self.ok("he\u200bllo")["Hidden characters"])
        self.assertFalse(self.ok("a " * check.limits()[KIND])["Length"])

    def test_words_the_user_never_says(self):
        voice = os.path.join(ROOT, "templates", "voice.md")
        self.assertFalse(self.ok("What a journey.", voice)["Your style"])
        self.assertTrue(self.ok("What a day.", voice)["Your style"])


class Skills(unittest.TestCase):
    def test_eleven_skills_with_matching_names(self):
        names = sorted(d for d in os.listdir(SK) if os.path.isdir(os.path.join(SK, d)))
        self.assertEqual(len(names), 11)
        for n in names:
            head = read("skills", n, "SKILL.md").split("---")[1]
            self.assertIn(f"name: {n}\n", head)
            self.assertLess(len(head), 1024)

    def test_every_link_and_command_exists(self):
        names = set(os.listdir(SK))
        for path in ["README.md"] + [f"skills/{n}/SKILL.md" for n in names]:
            text = read(path)
            for cmd in re.findall(r"(?<=[`\s])/([a-z]+-[a-z-]+)\b", text):
                self.assertIn(cmd, names, path)
            if path == "README.md":
                for link in re.findall(r"\]\(((?!http)[^)]+)\)", text):
                    self.assertTrue(os.path.exists(os.path.join(ROOT, link)), link)

    def test_json_files(self):
        for p in (".mcp.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
            json.loads(read(p))


if __name__ == "__main__":
    unittest.main()
