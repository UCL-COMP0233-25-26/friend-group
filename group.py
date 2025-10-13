"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = {
    "Jill": {
        "age": 26,
        "job": "biologist",
        "connections": {
            "friend": ["Zalika"],
            "partner": ["John"]
        }
    },
    "Zalika": {
        "age": 28,
        "job": "artist",
        "connections": {
            "friend": ["Jill"]
        }
    },
    "John": {
        "age": 27,
        "job": "writer",
        "connections": {
            "partner": ["Jill"]
        }
    },
    "Nash": {
        "age": 34,
        "job": "chef",
        "connections": {
            "cousin": ["John"],
            "landlord": ["Zalika"]
        }
    }
}
