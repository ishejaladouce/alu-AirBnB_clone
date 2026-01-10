#!/usr/bin/python3
"""
Simple test for BaseModel without storage dependency
"""

from models.base_model import BaseModel

# Test 1: Create instance
print("Test 1: Creating BaseModel instance")
my_model = BaseModel()
print(my_model)

# Test 2: Check attributes
print("\nTest 2: Checking attributes")
print(f"ID: {my_model.id}")
print(f"Type of ID: {type(my_model.id)}")
print(f"Created at: {my_model.created_at}")
print(f"Type of created_at: {type(my_model.created_at)}")

# Test 3: to_dict method
print("\nTest 3: Testing to_dict method")
my_model_json = my_model.to_dict()
print("Dictionary representation:")
for key in my_model_json.keys():
    print(f"    {key}: ({type(my_model_json[key]).__name__}) - {my_model_json[key]}")

# Test 4: Create from dictionary
print("\nTest 4: Creating from dictionary")
my_new_model = BaseModel(**my_model_json)
print(my_new_model)

# Test 5: Verify they are different instances
print(f"\nTest 5: Different instances: {my_model is not my_new_model}")
print(f"Same ID: {my_model.id == my_new_model.id}")