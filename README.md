# AirBnB Clone - The Console

![hbnb logo](https://via.placeholder.com/400x100.png?text=hbnb)

## Description

This project is the first step towards building a full web application: the **AirBnB clone**. This first step consists of a custom command-line interface (CLI) for data management, and the base classes for the storage of this data.

## The Command Interpreter

The command interpreter (console) allows us to manage the objects of our project:
- Create a new object (ex: a new User or a new Place)
- Retrieve an object from a file, a database, etc.
- Do operations on objects (count, compute stats, etc.)
- Update attributes of an object
- Destroy an object

### How to Start

```bash
$ ./console.py
```

### How to Use

The console works in interactive mode:

```bash
$ ./console.py
(hbnb) help

Documented commands (type help <topic>):
========================================
EOF  help  quit

(hbnb) quit
$
```

And also in non-interactive mode:

```bash
$ echo "help" | ./console.py
(hbnb)

Documented commands (type help <topic>):
========================================
EOF  help  quit
(hbnb)
$
```

### Available Commands

| Command | Description |
|---------|-------------|
| `quit` | Exits the console |
| `EOF` | Exits the console (Ctrl+D) |
| `help` | Displays help for commands |
| `create <class>` | Creates a new instance of a class |
| `show <class> <id>` | Shows an instance based on class and id |
| `destroy <class> <id>` | Deletes an instance based on class and id |
| `all [class]` | Shows all instances, or all instances of a class |
| `update <class> <id> <attr> <value>` | Updates an instance's attribute |

## Classes

| Class | Description |
|-------|-------------|
| `BaseModel` | Base class for all models, handles initialization, serialization, and deserialization |
| `User` | User information (email, password, name) |
| `State` | State information |
| `City` | City information (linked to State) |
| `Amenity` | Amenity information |
| `Place` | Place/listing information |
| `Review` | Review information (linked to Place and User) |

## File Storage

Objects are serialized to a JSON file for persistence. The `FileStorage` class handles:
- Serialization: converting objects to JSON format
- Deserialization: loading objects from JSON file

## Project Structure

```
alu-AirBnB_clone/
├── console.py          # Command interpreter
├── models/
│   ├── __init__.py     # Creates storage instance
│   ├── base_model.py   # BaseModel class
│   ├── user.py         # User class
│   ├── state.py        # State class
│   ├── city.py         # City class
│   ├── amenity.py      # Amenity class
│   ├── place.py        # Place class
│   ├── review.py       # Review class
│   └── engine/
│       ├── __init__.py
│       └── file_storage.py  # FileStorage class
├── tests/              # Unit tests
├── AUTHORS             # Project contributors
└── README.md           # Project documentation
```

## Requirements

### Python Scripts
- Python 3.8.5
- pycodestyle 2.7.*
- All files must be executable
- All files must end with a new line

### Unit Tests
- All test files inside `tests/` folder
- Use `unittest` module
- Execute with: `python3 -m unittest discover tests`

## Authors

See [AUTHORS](AUTHORS) file for list of contributors.
