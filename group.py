"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...


my_group = {
    "Jiageng": {
        "age": 99,
        "job": "Prof",
        "connections": [
            {"relation": "friend", "name": "Junying"},
            {"relation": "friend", "name": "Luyuan"}
        ]
    },
    "Junying": {
        "age": 22,
        "job": "Student",
        "connections": [
            {"relation": "friend", "name": "Jiageng"},
            {"relation": "colleague", "name": "Luyuan"}
        ]
    },
    "Luyuan": {
        "age": 22,
        "job": "Student",
        "connections": [
            {"relation": "friend", "name": "Jiageng"},
            {"relation": "colleague", "name": "Junying"}
        ]
    }
}

print("Group of acquaintances:\n")

for person, info in my_group.items():
    print(f"{person} ({info['age']}), a {info['job']}.")
    
    if "connections" in info and info["connections"]:
        print("  Connections:")
        for c in info["connections"]:
            print(f"    - {c['relation'].capitalize()}: {c['name']}")
    else:
        print("  No listed connections.")
    
    print()