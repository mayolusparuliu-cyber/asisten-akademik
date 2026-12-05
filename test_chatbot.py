import unittest
from chatbot_engine import AcademicChatbot

class TestAcademicChatbot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bot = AcademicChatbot()

    def test_krs(self):
        self.assertEqual(self.bot.respond("Bagaimana cara mengisi KRS?")["intent"], "krs")

    def test_uas(self):
        self.assertEqual(self.bot.respond("Kapan jadwal UAS?")["intent"], "uas")

    def test_nilai(self):
        self.assertEqual(self.bot.respond("Bagaimana cara cek nilai saya?")["intent"], "nilai")

    def test_unknown_fallback(self):
        result = self.bot.respond("Apa resep membuat kue?")
        self.assertTrue(result["fallback"])
        self.assertIsNone(result["intent"])

    def test_empty_input(self):
        result = self.bot.respond("")
        self.assertTrue(result["fallback"])
        self.assertIn("pertanyaan", result["answer"].lower())

    def test_payment(self):
        self.assertEqual(self.bot.respond("Bagaimana pembayaran uang kuliah?")["intent"], "pembayaran")

if __name__ == "__main__":
    unittest.main()
