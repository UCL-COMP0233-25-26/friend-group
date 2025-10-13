"""An example of how to represent a group of acquaintances in Python."""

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
    },
    "Nash": {
        "name": "Nash",
        "age": 34,
        "job": ["chef"],
        "connections": {"John": {"cousin"}, "Zalika": {"landord"}}
    }
}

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

