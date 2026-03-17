import unittest
from EmotionDetection.emotion_detection import emotion_detector

class TestEmotionDetector(unittest.TestCase):
    def test_emotion_detector(self):
        # Kiểm tra Joy
        res1 = emotion_detector("I am glad this happened")
        self.assertEqual(res1['dominant_emotion'], 'joy')
        # Kiểm tra Anger
        res2 = emotion_detector("I am really mad about this")
        self.assertEqual(res2['dominant_emotion'], 'anger')
        # Kiểm tra Sadness
        res3 = emotion_detector("I am so sad about this")
        self.assertEqual(res3['dominant_emotion'], 'sadness')

if __name__ == "__main__":
    unittest.main()