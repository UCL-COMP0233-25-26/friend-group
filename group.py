"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

# group.py

# A representation of a group of acquaintances using dictionaries and lists.

my_group = {
    "Jill": {
        "age": 26,
        "job": "Biologist",
        "connections": {
            "Zalika": "friend",
            "John": "partner"
        }
    },
    "Zalika": {
        "age": 28,
        "job": "Artist",
        "connections": {
            "Jill": "friend"
        }
    },
    "John": {
        "age": 27,
        "job": "Writer",
        "connections": {
            "Jill": "partner"
        }
    },
    "Nash": {
        "age": 34,
        "job": "Chef",
        "connections": {
            "John": "cousin",
            "Zalika": "landlord"
        }
    }
}

# Print the structure to verify
if __name__ == "__main__":
    from pprint import pprint
    pprint(my_group)
