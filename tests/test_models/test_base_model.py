#!/usr/bin/python3
"""Unit tests for BaseModel class."""
import unittest
from datetime import datetime
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Test cases for BaseModel class."""

    def test_init_no_args(self):
        """Test initialization without arguments."""
        model = BaseModel()
        self.assertIsInstance(model.id, str)
        self.assertIsInstance(model.created_at, datetime)
        self.assertIsInstance(model.updated_at, datetime)

    def test_init_with_kwargs(self):
        """Test initialization with keyword arguments."""
        dt = datetime.now()
        dt_iso = dt.isoformat()
        model = BaseModel(id="123", created_at=dt_iso, updated_at=dt_iso)
        self.assertEqual(model.id, "123")
        self.assertEqual(model.created_at, dt)
        self.assertEqual(model.updated_at, dt)

    def test_id_is_unique(self):
        """Test that each instance has unique id."""
        model1 = BaseModel()
        model2 = BaseModel()
        self.assertNotEqual(model1.id, model2.id)

    def test_str(self):
        """Test __str__ method."""
        model = BaseModel()
        expected = "[BaseModel] ({}) {}".format(model.id, model.__dict__)
        self.assertEqual(str(model), expected)

    def test_save(self):
        """Test save method updates updated_at."""
        model = BaseModel()
        old_updated_at = model.updated_at
        model.save()
        self.assertNotEqual(model.updated_at, old_updated_at)
        self.assertGreater(model.updated_at, old_updated_at)

    def test_to_dict(self):
        """Test to_dict method."""
        model = BaseModel()
        model.name = "Test"
        model.number = 42
        d = model.to_dict()
        self.assertEqual(d["__class__"], "BaseModel")
        self.assertEqual(d["id"], model.id)
        self.assertEqual(d["name"], "Test")
        self.assertEqual(d["number"], 42)
        self.assertIsInstance(d["created_at"], str)
        self.assertIsInstance(d["updated_at"], str)

    def test_to_dict_datetime_format(self):
        """Test that to_dict datetime is in ISO format."""
        model = BaseModel()
        d = model.to_dict()
        self.assertEqual(d["created_at"], model.created_at.isoformat())
        self.assertEqual(d["updated_at"], model.updated_at.isoformat())


if __name__ == "__main__":
    unittest.main()
