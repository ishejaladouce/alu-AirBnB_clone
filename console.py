#!/usr/bin/python3
"""
The Console - Your Friendly AirBnB Command Center

This is where the magic happens! Think of this as mission control
for managing all your AirBnB objects. Type commands, and watch things happen.
"""
import cmd
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review
from models import storage


class HBNBCommand(cmd.Cmd):
    """
    Welcome to the Command Interpreter - Your Digital Concierge

    This class is your personal assistant for managing the AirBnB system.
    It understands various commands to create, view, update, and delete objects.
    """
    prompt = "(hbnb) "  # This is where you'll type your commands
    valid_classes = [    # Here's what you can work with:
        "BaseModel",
        "User",
        "State",
        "City",
        "Amenity",
        "Place",
        "Review"
    ]

    def do_quit(self, arg):
        """Say goodbye and exit the program"""
        return True

    def do_EOF(self, arg):
        """Exit gracefully when you press Ctrl+D (or Ctrl+Z on Windows)"""
        print()  # Just a friendly newline before we go
        return True

    def emptyline(self):
        """When you press Enter without typing anything... nothing happens!"""
        pass

    def do_create(self, arg):
        """
        Bring a new object to life!

        Example:
            create User    # Makes a brand new user
            create Place   # Creates a new place to stay
        """
        if not arg:
            print("Oops! Need to know what you want to create.")
            return

        if arg not in self.valid_classes:
            print("Sorry, that type of object doesn't exist in our system.")
            return

        # Matching names to actual object types
        class_factory = {
            "BaseModel": BaseModel,
            "User": User,
            "State": State,
            "City": City,
            "Amenity": Amenity,
            "Place": Place,
            "Review": Review
        }

        # Create the new object and give it a warm welcome
        new_obj = class_factory[arg]()
        new_obj.save()      # Don't forget to save it!
        print(new_obj.id)   # Here's its unique ID - don't lose it!

    def do_show(self, arg):
        """
        Let's take a look at an object!

        Need to see what's stored inside? This shows you everything.

        Example:
            show User 1234-5678    # Reveals all details about this user
        """
        args = arg.split()

        if len(args) == 0:
            print("Wait, what type of object are we looking for?")
            return

        if args[0] not in self.valid_classes:
            print("Hmm, that object type isn't in our database.")
            return

        if len(args) < 2:
            print("Almost there! Which specific object (need its ID)?")
            return

        object_key = f"{args[0]}.{args[1]}"
        all_objects = storage.all()

        if object_key not in all_objects:
            print("Couldn't find that one in our collection.")
            return

        print(all_objects[object_key])  # Here it is in all its glory!

    def do_destroy(self, arg):
        """
        Time for some cleanup - remove an object permanently

        Warning: This can't be undone! Make sure you mean it.

        Example:
            destroy Place 8765-4321    # Removes this place forever
        """
        args = arg.split()

        if len(args) == 0:
            print("Need to know what type of object to remove.")
            return

        if args[0] not in self.valid_classes:
            print("Can't delete what doesn't exist!")
            return

        if len(args) < 2:
            print("Which one should I remove? Need an ID.")
            return

        object_key = f"{args[0]}.{args[1]}"
        all_objects = storage.all()

        if object_key not in all_objects:
            print("Nothing to delete - it's not in our records.")
            return

        # And... it's gone!
        del all_objects[object_key]
        storage.save()  # Make sure our changes stick

    def do_all(self, arg):
        """
        Show me everything! (or just a specific type)

        Like opening the storage closet to see all your objects.

        Examples:
            all             # Shows everything in the system
            all User        # Just shows users, nothing else
        """
        all_objects = storage.all()
        display_list = []

        if not arg:
            # The grand tour - every single object
            for obj in all_objects.values():
                display_list.append(str(obj))
        else:
            # Let's check if this type exists first
            if arg not in self.valid_classes:
                print("Sorry, we don't have any of those.")
                return

            # Just objects of one type, please
            for key, obj in all_objects.items():
                if key.startswith(arg + "."):
                    display_list.append(str(obj))

        print(display_list)  # Voilà!

    def do_update(self, arg):
        """
        Make some changes to an existing object

        Found a typo? Need to update information? This is your tool.

        Example:
            update User abcd-1234 email "new@email.com"
        """
        args = arg.split()

        if len(args) == 0:
            print("What type of object needs updating?")
            return

        if args[0] not in self.valid_classes:
            print("Can't update something that doesn't exist!")
            return

        if len(args) < 2:
            print("Which object should I update? Need an ID.")
            return

        object_key = f"{args[0]}.{args[1]}"
        all_objects = storage.all()

        if object_key not in all_objects:
            print("Hmm, I don't see that object anywhere.")
            return

        if len(args) < 3:
            print("What part of it do you want to change?")
            return

        if len(args) < 4:
            print("And what should the new value be?")
            return

        obj = all_objects[object_key]
        attribute_name = args[2]
        new_value = args[3]

        # Clean up the value if it's in quotes
        if new_value.startswith('"') and new_value.endswith('"'):
            new_value = new_value[1:-1]

        # Try to keep the same data type if we can
        if hasattr(obj, attribute_name):
            current_type = type(getattr(obj, attribute_name))
            try:
                new_value = current_type(new_value)
            except (ValueError, TypeError):
                # If conversion fails, we'll keep it as-is
                pass
        else:
            # Smart guessing for new attributes
            try:
                # Maybe it's a whole number?
                new_value = int(new_value)
            except ValueError:
                try:
                    # Or maybe a decimal number?
                    new_value = float(new_value)
                except ValueError:
                    # Okay, let's just keep it as text
                    pass

        # Apply the update and save the changes
        setattr(obj, attribute_name, new_value)
        obj.save()


if __name__ == '__main__':
    # Fire up the command interpreter!
    HBNBCommand().cmdloop()
