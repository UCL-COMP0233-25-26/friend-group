"""An example of how to represent a group of acquaintances in Python."""

# Define an example group
my_group = {
    "Jill": {
        "name": "Jill",
        "age": 26,
        "job": ["biologist"],
        "connections": {"Zalika": {"friend"}, "John": {"partner"}}
    },
    "Zalika": {
        "name": "Zalika",
        "age": 28,
        "job": ["artist"],
        "connections": {"Jill": {"friend"}}
    },
    "John": {
        "name": "John",
        "age": 27,
        "job": ["writer"],
        "connections": {"Jill": {"partner"}}
    }
}

# Define the add_person function
def add_person(group, name, age=None, job=None, connections=None):
    if name not in group:
        group[name] = {
            "name": name,
            "age": age,
            "job": job if job is not None else [],
            "connections": connections if connections is not None else {}
        }

# Example usage:
add_person(
    my_group,
    "Alice",
    age=30,
    job=["engineer"],
    connections={"Jill": "colleague", "John": "landlord"}
)
print(my_group)

# define average_age() function that calculates the average age of all people in my_group
def average_age(group):
    total_age = 0
    count = 0
    for person in group.values():
        if "age" in person and person["age"] is not None:
            total_age += person["age"]
            count += 1
    return total_age / count if count > 0 else 0

# Example usage:
avg_age = average_age(my_group)
print(f"The average age in the group is: {avg_age}")

