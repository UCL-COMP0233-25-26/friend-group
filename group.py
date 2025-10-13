"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

# Define the group of people as a dictionary
mygroup = {
    "Ashley": {
        "age": 22,
        "job": "student",
        "connections": {
            "friend": ["meng"],
            "partner": ["meng"]
        }
    },
    "Zalika": {
        "age": 28,
        "job": "artist",
        "connections": {
            "friend": ["Jill"]
        }
    }
    
}

# Print all people in the group
for name, info in group.items():
    print(f"\n{name} ({info['age']} years old, {info['job']})")
    for relation, others in info["connections"].items():
        print(f"  {relation}: {', '.join(others)}")
