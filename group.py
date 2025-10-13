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
    },
    "John":{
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
            "landlord_of": ["Zalika"]
        }
    }
    
}

# Print all people in the group
for name, info in mygroup.items():
    print(f"\n{name} ({info['age']} years old, {info['job']})")
    for relation, others in info["connections"].items():
        print(f"  {relation}: {', '.join(others)}")
# -----------------------------------------------------
# 1️⃣ forget(person1, person2)
#     Remove all connections between person1 and person2
# -----------------------------------------------------
def forget(person1, person2):
    """Remove all relationships between person1 and person2."""
    if person1 not in mygroup or person2 not in mygroup:
        print("One of the persons does not exist.")
        return

    # Remove person2 from person1's connections
    for rel, people in mygroup[person1]["connections"].items():
        if person2 in people:
            people.remove(person2)

    # Remove person1 from person2's connections
    for rel, people in mygroup[person2]["connections"].items():
        if person1 in people:
            people.remove(person1)


# -----------------------------------------------------
# 2️⃣ add_person(name, age, job, relations)
#     Add a new person to the group
# -----------------------------------------------------
def add_person(name, age, job=None, relations=None):
    """Add a new person with their details and relationships."""
    if name in mygroup:
        print(f"{name} already exists in the group.")
        return

    # Create new person entry
    mygroup[name] = {
        "age": age,
        "job": job,
        "connections": {}
    }

    # Add relationships if provided
    if relations:
        for rel_type, others in relations.items():
            mygroup[name]["connections"][rel_type] = others
            # Optional: make relationships symmetric
            for other in others:
                if other in mygroup:
                    mygroup[other]["connections"].setdefault(rel_type, []).append(name)


# -----------------------------------------------------
# 3️⃣ average_age()
#     Compute the mean age of everyone in the group
# -----------------------------------------------------
def average_age():
    """Return the mean age for the group."""
    ages = [info["age"] for info in mygroup.values()]
    return sum(ages) / len(ages)


# -----------------------------------------------------
# Example Usage
# -----------------------------------------------------
if __name__ == "__main__":
    print("\n--- Before changes ---")
    print(mygroup.keys())

    # Forget Jill and Zalika
    forget("Jill", "Zalika")

    # Add a new person
    add_person("Ava", 31, "engineer", {"friend": ["John"]})

    # Calculate average age
    print("\nAverage age:", average_age())

    print("\n--- After changes ---")
    for name, info in mygroup.items():
        print(f"\n{name} ({info['age']} years old, {info['job']})")
        for rel, others in info["connections"].items():
            print(f"  {rel}: {others}")
# -------------------------------------
# Comprehension expressions section
# -------------------------------------

max_age = max([info["age"] for info in group.values()])
print(f"Maximum age in group: {max_age}")


avg_relations = sum([len(sum(p["connections"].values(), [])) for p in group.values()]) / len(group)
print(f"Average number of relations per person: {avg_relations:.2f}")


max_age_with_relations = max([p["age"] for p in group.values() if len(p["connections"]) > 0])
print(f"Max age among people with at least one relation: {max_age_with_relations}")


max_age_with_friends = max([
    p["age"] for p in group.values()
    if "friend" in p["connections"] and len(p["connections"]["friend"]) > 0
])
print(f"Max age among people with at least one friend: {max_age_with_friends}")