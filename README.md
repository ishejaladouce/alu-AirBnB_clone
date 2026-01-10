# alu_AirBnB Clone

## Project Description
A command-line interface to manage AirBnB objects. Create, view, update, and delete users, places, cities, states, amenities, and reviews through a simple terminal interface.

## Quick Start

### Installation
```bash
git clone https://github.com/ishejaladouce/alu-AirBnB_clone.git
cd alu-AirBnB_clone
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install pycodestyle
```

### Starting the Console
```bash
./console.py
# or
python3 console.py
```

You'll see: `(hbnb)`

## Basic Commands

| Command | Example | Description |
|---------|---------|-------------|
| `create` | `create User` | Create new object |
| `show` | `show User 123` | Show object details |
| `destroy` | `destroy User 123` | Delete object |
| `all` | `all` or `all User` | List objects |
| `update` | `update User 123 email "test@email.com"` | Update object |
| `quit` | `quit` | Exit console |
| `help` | `help` or `help create` | Get help |

## Examples

```bash
# Create a user
(hbnb) create User
# Output: 49faff9a-6318-451f-87b6-910505c55907

# Show user details
(hbnb) show User 49faff9a-6318-451f-87b6-910505c55907

# Update user email
(hbnb) update User 49faff9a-6318-451f-87b6-910505c55907 email "user@example.com"

# List all users
(hbnb) all User

# Exit
(hbnb) quit
```

## Models Available
- **BaseModel** - Parent class for all models
- **User** - Users with email, password, first/last names
- **State** - Geographical states
- **City** - Cities within states
- **Amenity** - Property amenities
- **Place** - Rental properties
- **Review** - User reviews

## Testing
```bash
# Run all tests
python3 -m unittest discover tests

# Check code style
pycodestyle models/ tests/ console.py
```

## Project Structure
```
alu-AirBnB_clone/
├── models/          # All data models
├── tests/           # Unit tests
├── console.py       # Command interpreter
├── README.md        # This file
├── AUTHORS          # Contributors
└── requirements.txt # Dependencies
```

## Team
- Ladouce Isheja: Core models and storage
- Maellene Mpinganzima: Console and additional models

## Acknowledgments
Developed as part of ALU curriculum. All tests pass PEP8 compliance.
