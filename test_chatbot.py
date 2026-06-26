# ============================================================
#  test_chatbot.py — Unit Tests for Rule-Based Chatbot
# ============================================================
#  Run with:  python -m pytest test_chatbot.py -v
#         or: python test_chatbot.py
# ============================================================

import unittest
from chatbot import get_reply


class TestGreetings(unittest.TestCase):
    def test_hello(self):
        self.assertIn("Hi", get_reply("hello"))

    def test_hi(self):
        self.assertIn("Hi", get_reply("hi"))

    def test_hey(self):
        self.assertIn("Hi", get_reply("hey"))

    def test_case_insensitive(self):
        self.assertIn("Hi", get_reply("HELLO"))
        self.assertIn("Hi", get_reply("Hello"))


class TestHowAreYou(unittest.TestCase):
    def test_how_are_you(self):
        self.assertIn("great", get_reply("how are you"))

    def test_whats_up(self):
        self.assertIn("great", get_reply("what's up"))


class TestFarewell(unittest.TestCase):
    def test_bye(self):
        self.assertIn("Goodbye", get_reply("bye"))

    def test_goodbye(self):
        self.assertIn("Goodbye", get_reply("goodbye"))

    def test_see_you(self):
        self.assertIn("Goodbye", get_reply("see you"))


class TestIdentity(unittest.TestCase):
    def test_name(self):
        reply = get_reply("what's your name")
        self.assertIn("chatbot", reply.lower())


class TestThanks(unittest.TestCase):
    def test_thanks(self):
        self.assertIn("welcome", get_reply("thanks").lower())

    def test_thank_you(self):
        self.assertIn("welcome", get_reply("thank you").lower())


class TestHelp(unittest.TestCase):
    def test_help_lists_commands(self):
        reply = get_reply("help")
        self.assertIn("hello", reply.lower())
        self.assertIn("bye", reply.lower())


class TestJoke(unittest.TestCase):
    def test_joke(self):
        self.assertIn("atoms", get_reply("tell me a joke"))


class TestFallback(unittest.TestCase):
    def test_unknown_input(self):
        reply = get_reply("random gibberish xyz")
        self.assertIn("don't understand", reply.lower())

    def test_empty_input(self):
        reply = get_reply("")
        self.assertIn("anything", reply.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
