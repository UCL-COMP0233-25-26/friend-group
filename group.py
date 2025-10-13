"""An example of how to represent a group of acquaintances in Python."""

# A dictionary representing the group
my_group = {
    "Jill": {
        "age": 26,
        "job": "biologist",
        "connections": {
            "Zalika": "friend",
            "John": "partner"
        }
    },
    "Zalika": {
        "age": 28,
        "job": "artist",
        "connections": {
            "Jill": "friend"
        }
    },
    "John": {
        "age": 27,
        "job": "writer",
        "connections": {
            "Jill": "partner"
        }
    },
    "Nash": {
        "age": 34,
        "job": "chef",
        "connections": {
            "John": "cousin",
            "Zalika": "landlord"
        }
    }
}

# Example: print information nicely
if __name__ == "__main__":
    for person, info in my_group.items():
        print(f"{person} ({info['age']} yrs, {info['job']}) connections:")
        for friend, relation in info["connections"].items():
            print(f"  - {relation} of {friend}")
        print()
