#!/usr/bin/python3
"""
Defines BaseModel class for AirBnB clone
"""

import uuid
from datetime import datetime


class BaseModel:
    """
    BaseModel class that defines all common attributes/methods
    for other classes in the AirBnB clone project
    """

    def __init__(self, *args, **kwargs):
        """
        Initializes a new BaseModel instance

        Args:
            *args: Unused
            **kwargs: Dictionary representation of an instance
        """
        from models import storage

        if kwargs and len(kwargs) > 0:
            # Create instance from dictionary representation
            for key, value in kwargs.items():
                if key == "__class__":
                    continue
                elif key in ["created_at", "updated_at"]:
                    # Convert string to datetime object
                    setattr(self, key, datetime.fromisoformat(value))
                else:
                    setattr(self, key, value)
        else:
            # Create new instance
            self.id = str(uuid.uuid4())
            self.created_at = datetime.now()
            self.updated_at = self.created_at
            storage.new(self)

    def __str__(self):
        """
        Returns string representation of the instance

        Returns:
            str: String in format [<class name>] (<self.id>) <self.__dict__>
        """
        return f"[{self.__class__.__name__}] ({self.id}) {self.__dict__}"

    def save(self):
        """
        Updates the updated_at attribute with current datetime
        and saves to storage
        """
        from models import storage
        self.updated_at = datetime.now()
        storage.save()

    def to_dict(self):
        """
        Converts instance to dictionary for serialization

        Returns:
            dict: Dictionary containing all keys/values of instance
        """
        obj_dict = self.__dict__.copy()
        obj_dict["__class__"] = self.__class__.__name__
        obj_dict["created_at"] = self.created_at.isoformat()
        obj_dict["updated_at"] = self.updated_at.isoformat()
        return obj_dict
