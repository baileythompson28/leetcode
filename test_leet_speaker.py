import unittest
from leet_speaker import LeetSpeaker

class TestLeetSpeaker(unittest.TestCase):
    def translate(self):
        self.assertEqual(LeetSpeaker.translate("apple", 0))
        self.assertEqual(LeetSpeaker.translate("apple", 1))
        self.assertEqual(LeetSpeaker.translate("apple", 2))
        self.assertEqual(LeetSpeaker.translate("apple", 3))
        self.assertEqual(LeetSpeaker.translate("AppLE", 0))
        self.assertEqual(LeetSpeaker.translate("5 ApPlE piEs", 1))

    def exceptions(self):
        # with self.assertRaises(ValueError):
        #     LeetSpeaker.translate("apple", -1)
        
        with self.assertRaises(TypeError):
            LeetSpeaker.translate("apple", "cat")
        
        with self.assertRaises(TypeError):
            LeetSpeaker.translate("apple", 1.5)

if __name__ == '__main__':
    unittest.main()
