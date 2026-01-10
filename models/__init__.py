#!/usr/bin/python3
"""
Initialize models package
Creates a unique FileStorage instance for the application
"""

from models.engine.file_storage import FileStorage

# Create a unique FileStorage instance
storage = FileStorage()

# Load existing data
storage.reload()
