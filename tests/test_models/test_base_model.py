#!/usr/bin/python3
"""
Unit tests for BaseModel class
"""

import unittest
import os
import json
from datetime import datetime
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Test cases for BaseModel class"""
    
    def setUp(self):
        """Set up test environment"""
        self.model = BaseModel()
        self.model.name = "Test Model"
        self.model.number = 89
    
    def tearDown(self):
        """Clean up after tests"""
        try:
            os.remove("file.json")
        except FileNotFoundError:
            pass
    
    def test_instance_creation(self):
        """Test BaseModel instance creation"""
        self.assertIsInstance(self.model, BaseModel)
        self.assertIsInstance(self.model.id, str)
        self.assertIsInstance(self.model.created_at, datetime)
        self.assertIsInstance(self.model.updated_at, datetime)
    
    def test_unique_id(self):
        """Test that each instance has unique ID"""
        model2 = BaseModel()
        self.assertNotEqual(self.model.id, model2.id)
    
    def test_str_representation(self):
        """Test __str__ method"""
        expected = f"[BaseModel] ({self.model.id}) {self.model.__dict__}"
        self.assertEqual(str(self.model), expected)
    
    def test_save_method(self):
        """Test save method creates JSON file"""
        # Ensure file doesn't exist initially
        if os.path.exists("file.json"):
            os.remove("file.json")
        
        self.assertFalse(os.path.exists("file.json"))
        self.model.save()
        self.assertTrue(os.path.exists("file.json"))
        
        # Verify file contains the model data
        with open("file.json", 'r') as f:
            content = json.load(f)
        
        key = f"BaseModel.{self.model.id}"
        self.assertIn(key, content)
    
    def test_to_dict_method(self):
        """Test to_dict method"""
        model_dict = self.model.to_dict()
        
        # Check required keys
        required_keys = ["id", "created_at", "updated_at", "__class__"]
        for key in required_keys:
            self.assertIn(key, model_dict)
        
        # Check data types
        self.assertIsInstance(model_dict["id"], str)
        self.assertIsInstance(model_dict["created_at"], str)
        self.assertIsInstance(model_dict["updated_at"], str)
        self.assertEqual(model_dict["__class__"], "BaseModel")
        
        # Check custom attributes are included
        self.assertIn("name", model_dict)
        self.assertIn("number", model_dict)
    
    def test_from_dict(self):
        """Test creating instance from dictionary"""
        model_dict = self.model.to_dict()
        new_model = BaseModel(**model_dict)
        
        self.assertEqual(self.model.id, new_model.id)
        self.assertEqual(self.model.created_at, new_model.created_at)
        self.assertEqual(self.model.updated_at, new_model.updated_at)
        self.assertEqual(self.model.name, new_model.name)
        self.assertEqual(self.model.number, new_model.number)
        self.assertNotEqual(self.model, new_model)


if __name__ == "__main__":
    unittest.main()