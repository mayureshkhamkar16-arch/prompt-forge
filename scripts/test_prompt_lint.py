#!/usr/bin/env python3
"""Self-test for the power-word checks in prompt_lint.py. Run: python3 scripts/test_prompt_lint.py"""
import os, re, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prompt_lint import lint, power_words

def codes(text, target):
    return [r["code"] for r in lint(text, target)]

class PowerWords(unittest.TestCase):
    def test_bare_word_warns(self):
        self.assertIn("PW_NO_LIMIT", codes("Use a swarm and self-healing to build my app.", "claude-code"))

    def test_word_with_its_line_passes(self):
        text = ("Run up to 3 agents in parallel on independent parts. No two edit the same file.\n"
                "If a check fails, find the root cause, fix it and re-run. Max 3 attempts, then report what blocks you.")
        self.assertNotIn("PW_NO_LIMIT", codes(text, "claude-code"))

    def test_unsupported_target(self):
        self.assertIn("PW_UNSUPPORTED", codes("Spawn a sub-agent only when the work is independent and large.", "gpt"))
        self.assertNotIn("PW_UNSUPPORTED", codes("Spawn a sub-agent only when the work is independent and large.", "codex"))

    def test_rsi_expansion(self):
        self.assertIn("PW_RSI_EXPAND", codes("Use RSI: improve after each run if evals improve and I approve.", "claude"))
        self.assertNotIn("PW_RSI_EXPAND", codes("Use RSI (recursive self-improvement) if evals improve and I approve.", "claude"))

    def test_media_and_advisor(self):
        self.assertIn("PW_MEDIA", codes("Headphones on wool, use a swarm of agents --ar 4:5", "image"))
        self.assertIn("PW_DEPRECATED", codes("Consult opus as an advisor only before choosing an approach.", "claude-code"))

    def test_plain_prompt_untouched(self):
        self.assertFalse([c for c in codes("Write a haiku about rain in under 20 words.", "claude") if c.startswith("PW")])

    def test_everyday_words_are_not_power_words(self):
        for text, target in [
            ("You are a financial advisor for first-time buyers.", "gpt"),
            ("Give a compact summary of the report.", "claude"),
            ("Write a factory function that builds the client.", "claude-code"),
            ("Add retry with backoff to the HTTP client.", "claude-code"),
            ("Spawn enemies every 5 seconds in the game loop.", "claude-code"),
            ("Roles: admin, editor, viewer.", "claude-code"),
            ("Never call eval() on user input.", "claude-code"),
            ("Explain RSI and MACD for a swing trader.", "gpt"),
            ("Recommend three self-improvement books.", "gpt"),
            ("Lush orchestration, slow strings, 70 bpm", "music"),
            ("A swarm of bees over an old factory --ar 16:9", "image"),
            ("A compact car on a wet street --ar 16:9", "image"),
        ]:
            with self.subTest(text=text):
                self.assertFalse([c for c in codes(text, target) if c.startswith("PW")])

    def test_every_documented_line_is_detected_and_passes(self):
        ref = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "14-agent-power-words.md")
        with open(ref, encoding="utf-8") as f:
            lines = re.findall(r'\*\*Prompt line:\*\* "(.+)"', f.read())
        self.assertEqual(len(lines), 13)
        for text in lines:
            with self.subTest(text=text):
                self.assertTrue(power_words(re.sub(r"\{\{\w+\}\}", "VAR", text)))
                self.assertNotIn("PW_NO_LIMIT", codes(text, "codex"))

if __name__ == "__main__":
    unittest.main()
