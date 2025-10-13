"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

# my_group =


"""An example of how to represent a group of acquaintances in Python."""

people = {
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


for name, info in people.items():
    print(f"{name} ({info['age']} yrs, {info['job']}) knows:")
    for connection, relation in info["connections"].items():
        print(f"  - {connection} as {relation}")
    print()

