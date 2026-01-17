#!/usr/bin/python3
"""
FileStorage class module
Handles serialization/deserialization of objects to/from JSON
"""

import json
import os
from models.base_model import BaseModel


class FileStorage:
    """
    FileStorage class for serializing instances to JSON
    and deserializing JSON back to instances
    """

    __file_path = "file.json"
    __objects = {}

    def all(self):
        """
        Returns the dictionary __objects

        Returns:
            dict: All stored objects
        """
        return FileStorage.__objects

    def new(self, obj):
        """
        Adds a new object to __objects dictionary

        Args:
            obj: Object to store
        """
        key = f"{obj.__class__.__name__}.{obj.id}"
        FileStorage.__objects[key] = obj

    def save(self):
        """
        Serializes __objects to JSON file
        """
        obj_dict = {}
        for key, obj in FileStorage.__objects.items():
            obj_dict[key] = obj.to_dict()

        with open(FileStorage.__file_path, 'w', encoding='utf-8') as f:
            json.dump(obj_dict, f)

    def reload(self):
        """
        Deserializes the JSON file to __objects
        (only if the JSON file exists; otherwise, do nothing)
        """
        from models.base_model import BaseModel
        from models.user import User
        from models.state import State
        from models.city import City
        from models.amenity import Amenity
        from models.place import Place
        from models.review import Review

        classes = {
            "BaseModel": BaseModel,
            "User": User,
            "State": State,
            "City": City,
            "Amenity": Amenity,
            "Place": Place,
            "Review": Review
         }
        try:
            with open(FileStorage.__file_path, 'r', encoding='utf-8') as f:
                obj_dict = json.load(f)

                for key, value in obj_dict.items():
                    class_name = value['__class__']
                    if class_name in classes:
                        FileStorage.__objects[key] = classes[class_name](**value)
        except FileNotFoundError:
            pass
