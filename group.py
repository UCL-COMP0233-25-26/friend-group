"""An example of how to represent a group of acquaintances in Python."""

group = {
    'Jill': {
        'age': 26,
        'job': 'biologist',
        'connections': [
            {'person': 'Zalika', 'relationship': 'friend'},
            {'person': 'John', 'relationship': 'partner'}
        ]
    },
    'Zalika': {
        'age': 28,
        'job': 'artist',
        'connections': [
            {'person': 'Jill', 'relationship': 'friend'},
            {'person': 'Nash', 'relationship': 'tenant'}
        ]
    },
    'John': {
        'age': 27,
        'job': 'writer',
        'connections': [
            {'person': 'Jill', 'relationship': 'partner'},
            {'person': 'Nash', 'relationship': 'cousin'}
        ]
    },
    'Nash': {
        'age': 34,
        'job': 'chef',
        'connections': [
            {'person': 'John', 'relationship': 'cousin'},
            {'person': 'Zalika', 'relationship': 'landlord'}
        ]
    }
}

# Relationship mapping to make sure connections are bidirectional
RELATIONSHIP_MAP = {
    "friend": "friend",
    "partner": "partner",
    "colleague": "colleague",
    "cousin": "cousin",
    "landlord": "tenant",
    "tenant": "landlord",
    "parent": "child",
    "child": "parent",
    "teacher": "student",
    "student": "teacher",
    "grandparent": "grandchild",
    "grandchild": "grandparent"
}


#group = {}


def add_person(name, age, job=None):
    group[name] = {"age": age, "job": job, "connections": []}
    print(f"Added {name} to the group.")


def add_connection(person1, person2, relationship):
    if person1 not in group or person2 not in group:
        print("Both people must exist in the group first.")
        return
    group[person1]["connections"].append({"person": person2, "relationship": relationship})
    if relationship in RELATIONSHIP_MAP:
        reverse = RELATIONSHIP_MAP[relationship]  # Get the reverse relationship
        if not any(c["person"] == person1 for c in group[person2]["connections"]):   # Check to avoid duplicates
            group[person2]["connections"].append({"person": person1, "relationship": reverse})
    print(f"Added connection: {person1} —({relationship})→ {person2}")


def forget(person1, person2):
    if person1 not in group or person2 not in group:
        print("One or both people not found in the group.")
        return
    group[person1]["connections"] = [
        c for c in group[person1]["connections"] if c["person"] != person2
    ]
    group[person2]["connections"] = [
        c for c in group[person2]["connections"] if c["person"] != person1
    ]
    print(f"{person1} and {person2} no longer have any connection.")


def average_age():
    if not group:  # Avoid division by zero
        print("No people in the group yet.")
        return
    avg = sum(p["age"] for p in group.values()) / len(group)
    print(f"Average age: {avg:.1f}")


def show_group():
    if not group:
        print("The group is empty.")
        return
    for name, info in group.items():
        job_str = f", {info['job']}" if info['job'] else ""
        print(f"\n{name} ({info['age']}{job_str})")
        if info["connections"]:
            for c in info["connections"]:
                print(f"  - {c['person']} is their {c['relationship']}")
        else:
            print("  - No known connections")
    print()

def summary():
    print("Here's a summary of the group:")
    max_age = max([p["age"] for p in group.values()]) if group else 0
    print("The oldest person is " + str(max_age) + " years old.")
    avg_relationships = sum(len(p["connections"]) for p in group.values()) / len(group) if group else 0
    print(f"On average, each person has {avg_relationships:.1f} connections.")
    max_age_with_ge_one_relationship = max((p["age"] for p in group.values() if len(p["connections"]) >= 1), default=0)
    if max_age_with_ge_one_relationship:
        print(f"The oldest person with at least one connection is {max_age_with_ge_one_relationship} years old.")
    else:
        print("No person has at least one connection.")
    max_age_with_ge_one_friend = max((p["age"] for p in group.values() if any(c["relationship"] == "friend" for c in p["connections"])), default=0)
    if max_age_with_ge_one_friend:
        print(f"The oldest person with at least one friend is {max_age_with_ge_one_friend} years old.")
    else:
        print("No person has at least one friend.")

# Interactive command-line interface
def main():
    print("Welcome to the Friend Group Manager")
    print("Type 'help' to see available commands. Type 'exit' to quit.\n")

    while True:
        command = input("Enter command: ").strip().lower()

        if command == "exit":
            print("Goodbye!")
            break

        elif command == "help":
            print("""
Available commands:
  add          Add a new person
  connect      Add a relationship between two people
  forget       Remove a relationship between two people
  show         Show all people and their connections
  average      Show the average age of the group
  help         Show this help message
  exit         Quit the program
  summary      Show a summary of the group
""")

        elif command == "add":
            name = input("Name: ").strip()
            try:
                age = int(input("Age: ").strip())
            except ValueError:
                print("Age must be a number.")
                continue
            job = input("Job (optional): ").strip() or None
            add_person(name, age, job)

        elif command == "connect":
            p1 = input("Person 1: ").strip()
            p2 = input("Person 2: ").strip()
            relationship = input("Relationship: ").strip().lower()
            add_connection(p1, p2, relationship)

        elif command == "forget":
            p1 = input("Person 1: ").strip()
            p2 = input("Person 2: ").strip()
            forget(p1, p2)

        elif command == "show":
            show_group()

        elif command == "average":
            average_age()

        elif command == "summary":
            summary()

        else:
            print("Unknown command. Type 'help' for a list of commands.")


# Run the program
if __name__ == "__main__":
    main()

