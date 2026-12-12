"""
Unit testing of emotion_detection.py
"""
import unittest
from EmotionDetection.emotion_detection import emotion_detector

class TestEmotionDetector(unittest.TestCase):

    def test_emotion_detector(self):
        JOY_ = "I am glad this happened"
        ANGER_ = "I am really mad about this"
        DISGUST_ = "I feel disgusted just hearing about this"
        SADNESS_ = "I am so sad about this"
        FEAR_ = "I am really afraid that this will happen"

        # Test for each emotion
        result = emotion_detector(JOY_)
        self.assertEqual(result['dominant_emotion'], 'joy')

        result = emotion_detector(ANGER_)
        self.assertEqual(result['dominant_emotion'], 'anger')

        result = emotion_detector(DISGUST_)
        self.assertEqual(result['dominant_emotion'], 'disgust')

        result = emotion_detector(SADNESS_)
        self.assertEqual(result['dominant_emotion'], 'sadness')

        result = emotion_detector(FEAR_)
        self.assertEqual(result['dominant_emotion'], 'fear')

if __name__ == '__main__':
    unittest.main()