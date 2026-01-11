#!/usr/bin/python3
"""Unit tests for Review class."""
import unittest
from models.review import Review
from models.base_model import BaseModel


class TestReview(unittest.TestCase):
    """Test cases for Review class."""

    def test_inheritance(self):
        """Test that Review inherits from BaseModel."""
        review = Review()
        self.assertIsInstance(review, BaseModel)

    def test_attributes(self):
        """Test Review class attributes."""
        review = Review()
        self.assertEqual(review.place_id, "")
        self.assertEqual(review.user_id, "")
        self.assertEqual(review.text, "")

    def test_attribute_assignment(self):
        """Test attribute assignment."""
        review = Review()
        review.place_id = "place-123"
        review.user_id = "user-456"
        review.text = "Great place to stay!"
        self.assertEqual(review.place_id, "place-123")
        self.assertEqual(review.user_id, "user-456")
        self.assertEqual(review.text, "Great place to stay!")


if __name__ == "__main__":
    unittest.main()
