"""PYTHONPATH=compiler .venv/bin/python -m unittest discover -s tests/models"""
import gzip
import unittest
from unittest.mock import patch

import landmarks
from art import Model


class ModelCompression(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        block = Model()
        for i in range(40):
            block.box((i % 8) * 5, (i // 8) * 5, 0, 3, 3, i + 1, "677888")
        cls.blob = landmarks.encode(block, (1., 0.))[0]

    @unittest.skipUnless(landmarks.zopfli, "install compiler/model-requirements.txt")
    def test_real_model_is_smaller_repeatable_and_unchanged_after_inflation(self):
        result = landmarks.stored(self.blob)
        self.assertLess(len(result), len(self.blob))
        self.assertEqual(gzip.decompress(result), gzip.decompress(self.blob))
        self.assertEqual(result, landmarks.stored(self.blob))

    def test_original_is_kept_when_missing_or_no_smaller(self):
        with patch.object(landmarks, "zopfli", None):
            self.assertIs(landmarks.stored(self.blob), self.blob)
        with patch.object(landmarks, "zopfli", return_value=self.blob + b"extra"):
            self.assertIs(landmarks.stored(self.blob), self.blob)

    def test_rejects_wrong_payload_before_publication(self):
        with patch.object(landmarks, "zopfli", return_value=gzip.compress(b"wrong")):
            with self.assertRaisesRegex(ValueError, "round trip"):
                landmarks.stored(self.blob)
