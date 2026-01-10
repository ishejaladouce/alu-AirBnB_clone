#!/usr/bin/python3
"""
Integration test for BaseModel and FileStorage
"""

from models.base_model import BaseModel
from models import storage
import os

print("=== Integration Test ===")
print()

# Test 1: Create and save BaseModel
print("Test 1: Creating and saving BaseModel")
my_model = BaseModel()
my_model.name = "My First Model"
my_model.my_number = 89
print(my_model)
my_model.save()
print("Model saved")

# Test 2: Check storage
print("\nTest 2: Checking storage")
all_objs = storage.all()
print(f"Objects in storage: {len(all_objs)}")
for obj_id in all_objs.keys():
    print(f"    {obj_id}")

# Test 3: Check file creation
print("\nTest 3: Checking file.json")
if os.path.exists("file.json"):
    print("file.json exists")
    with open("file.json", 'r') as f:
        content = f.read()
    print(f"File content: {content[:100]}...")
else:
    print("file.json does not exist")

# Test 4: Test reload
print("\nTest 4: Testing reload")
# Clear current storage
storage._FileStorage__objects = {}
print(f"After clear: {len(storage.all())} objects")

# Reload from file
storage.reload()
print(f"After reload: {len(storage.all())} objects")

if len(storage.all()) > 0:
    print("Reload successful")
else:
    print("Reload failed")

print("\n=== Integration test complete ===")