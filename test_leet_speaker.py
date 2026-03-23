import unittest
from leet_speaker import LeetSpeaker

class TestLeetSpeaker(unittest.TestCase):
    def test_translate(self):
        self.assertEqual(LeetSpeaker.translate("apple", 0), "4|*|*13")
        self.assertEqual(LeetSpeaker.translate("apple", 1), "@|o|o|_€")
        self.assertEqual(LeetSpeaker.translate("apple", 2), "4|*|*13")
        self.assertEqual(LeetSpeaker.translate("apple", 3), "@|o|o|_€")
        self.assertEqual(LeetSpeaker.translate("AppLE", 0), "4|*|*13")
        self.assertEqual(LeetSpeaker.translate("5 ApPlE piEs", 1),"5 @|o|o|_€ |o!€$")

    def test_exceptions(self):
        # with self.assertRaises(ValueError):
        #     LeetSpeaker.translate("apple", -1)
        
        with self.assertRaises(TypeError):
            LeetSpeaker.translate("apple", "cat")
        
        with self.assertRaises(TypeError):
            LeetSpeaker.translate("apple", 1.5)

if __name__ == '__main__':
    unittest.main()
