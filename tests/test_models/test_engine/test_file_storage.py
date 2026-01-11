#!/usr/bin/python3
"""Unit tests for FileStorage class."""
import unittest
import os
import json
from models.engine.file_storage import FileStorage
from models.base_model import BaseModel


class TestFileStorage(unittest.TestCase):
    """Test cases for FileStorage class."""

    def setUp(self):
        """Set up test fixtures."""
        self.storage = FileStorage()

    def test_all_returns_dict(self):
        """Test that all() returns a dictionary."""
        all_objs = self.storage.all()
        self.assertIsInstance(all_objs, dict)

    def test_new(self):
        """Test new() method adds object to __objects."""
        model = BaseModel()
        key = "BaseModel.{}".format(model.id)
        all_objs = self.storage.all()
        self.assertIn(key, all_objs)

    def test_save_creates_file(self):
        """Test save() creates file.json."""
        self.storage.save()
        self.assertTrue(os.path.exists("file.json"))

    def test_save_file_content(self):
        """Test save() writes correct content."""
        model = BaseModel()
        model.name = "test"
        self.storage.save()
        with open("file.json", "r") as f:
            content = json.load(f)
        key = "BaseModel.{}".format(model.id)
        self.assertIn(key, content)

    def test_reload(self):
        """Test reload() restores objects."""
        model = BaseModel()
        model.name = "reload_test"
        model.save()
        key = "BaseModel.{}".format(model.id)
        new_storage = FileStorage()
        new_storage.reload()
        all_objs = new_storage.all()
        self.assertIn(key, all_objs)


if __name__ == "__main__":
    unittest.main()
