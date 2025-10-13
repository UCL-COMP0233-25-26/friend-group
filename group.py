"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = {
    "XingyuLiu": {
        "age": 22,
        "job": "student",
        "connections": {
            "friend": ["MiaoSu"],
            "partner": ["Natasha"]
        }
    },
    "MiaoSu": {
        "age": 22,
        "job": "student",
        "connections": {
            "friend": ["Natasha"]
        }
    },
    "Natasha": {
        "age": 25,
        "job": "student",
        "connections": {
            "partner": ["MiaoSu"],
            "sister": ["XingyuLiu"]
        }
    },
    
}

print(my_group["XingyuLiu"]["job"])
for name, info in my_group.items():
    print(f"{name} is {info['age']} years old and works as {info['job']}.")

for name, info in my_group.items():
    print(f"{name}'s connections:")
    for relation, people in info["connections"].items():
        print(f"  {relation}: {', '.join(people)}")

def forget(person1, person2):
    """Remove the connection between two people."""
    for connections, person1 in my_group and person2 in my_group:
        if person2 in people:
            people.remove(person2)
    for connections, person1 in my_group and person2 in my_group:
        if person1 in people:
            people.remove(person1)

def add_person(name, age, job, relations):
    """Add a new person to the group."""
    my_group[name] = {
        "age": age,
        "job": job,
        "connections": relations
    }

def average_age():
    """Calculate the average age of the group."""
    total_age = sum(person["age"] for person in my_group.values())
    return total_age / len(my_group)

