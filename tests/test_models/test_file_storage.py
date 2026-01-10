#!/usr/bin/python3
"""
Unit tests for FileStorage class
"""

import unittest
import os
import json
from models.base_model import BaseModel
from models.engine.file_storage import FileStorage
from models import storage


class TestFileStorage(unittest.TestCase):
    """Test cases for FileStorage class"""

    def setUp(self):
        """Set up test environment"""
        self.storage = FileStorage()
        self.model = BaseModel()
        self.model.name = "Test Model"

    def tearDown(self):
        """Clean up after tests"""
        try:
            os.remove("file.json")
        except FileNotFoundError:
            pass
        FileStorage._FileStorage__objects = {}

    def test_all_method(self):
        """Test all method returns dictionary"""
        all_objs = self.storage.all()
        self.assertIsInstance(all_objs, dict)

    def test_new_method(self):
        """Test new method adds object to storage"""
        self.storage.new(self.model)
        key = f"BaseModel.{self.model.id}"
        self.assertIn(key, self.storage.all())
        self.assertEqual(self.storage.all()[key], self.model)

    def test_save_method(self):
        """Test save method creates JSON file"""
        self.storage.new(self.model)
        self.storage.save()

        self.assertTrue(os.path.exists("file.json"))

        with open("file.json", 'r', encoding='utf-8') as f:
            content = json.load(f)

        key = f"BaseModel.{self.model.id}"
        self.assertIn(key, content)

        # Verify content matches model data
        model_data = content[key]
        self.assertEqual(model_data["id"], self.model.id)
        self.assertEqual(model_data["name"], "Test Model")
        self.assertEqual(model_data["__class__"], "BaseModel")

    def test_reload_method(self):
        """Test reload method loads objects from file"""
        # Save an object
        self.storage.new(self.model)
        self.storage.save()

        # Clear current objects
        FileStorage._FileStorage__objects = {}

        # Reload from file
        self.storage.reload()

        key = f"BaseModel.{self.model.id}"
        self.assertIn(key, self.storage.all())

        # Verify reloaded object has correct attributes
        reloaded_obj = self.storage.all()[key]
        self.assertEqual(reloaded_obj.id, self.model.id)
        self.assertEqual(reloaded_obj.name, "Test Model")

    def test_reload_no_file(self):
        """Test reload when no file exists"""
        if os.path.exists("file.json"):
            os.remove("file.json")

        # Should not raise exception
        try:
            self.storage.reload()
        except Exception as e:
            self.fail(f"reload() raised {type(e).__name__} unexpectedly!")

    def test_storage_instance(self):
        """Test that storage instance is created in __init__.py"""
        self.assertIsNotNone(storage)
        self.assertIsInstance(storage, FileStorage)


if __name__ == "__main__":
    unittest.main()
