#!/usr/bin/python3
"""Unit tests for City class."""
import unittest
from models.city import City
from models.base_model import BaseModel


class TestCity(unittest.TestCase):
    """Test cases for City class."""

    def test_inheritance(self):
        """Test that City inherits from BaseModel."""
        city = City()
        self.assertIsInstance(city, BaseModel)

    def test_attributes(self):
        """Test City class attributes."""
        city = City()
        self.assertEqual(city.state_id, "")
        self.assertEqual(city.name, "")

    def test_attribute_assignment(self):
        """Test attribute assignment."""
        city = City()
        city.state_id = "state-123"
        city.name = "San Francisco"
        self.assertEqual(city.state_id, "state-123")
        self.assertEqual(city.name, "San Francisco")


if __name__ == "__main__":
    unittest.main()
