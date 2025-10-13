"""An example of how to represent a group of acquaintances in Python."""

'''
Work with a partner to design a data structure to represent a group of
acquaintances using dictionaries and lists.
- Each person in the group has a name.
- Each person in the group has an age.
- Each person in the group can have a job.
- Each person can be connected to others in different ways, such as "friend", "granddaughter", "colleague" etc.

Think about how you want to represent the various types of information and the connections between them.

# Part 1
Create an example instance, in an editor or a notebook, of a structure for this group:
- Jill is 26, a biologist and she is Zalika's friend and John's partner.
- Zalika is 28, an artist, and Jill's friend
- John is 27, a writer, and Jill's partner.
- Nash is 34, a chef, John's cousin and Zalika's landlord.

Some things you may wish to consider in your model:
- Does it allow people who have no job?
- Does it allow people with no connections?
- Does it assume that connections are always reciprocal (e.g. if A is B's friend, does B
automatically consider A a friend too?)
'''

# Your code to go here...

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
    },
    "Nash": {
        "name": "Nash",
        "age": 34,
        "job": ["chef"],
        "connections": {"John": {"cousin"}, "Zalika": {"landord"}}
    }
}

# Define forget() to remove a connection between two people
def forget(group, person1, person2, relation=None):
    if person1 in group and person2 in group:
        if person2 in group[person1]["connections"]:
            if relation:
                group[person1]["connections"][person2].discard(relation)
                if not group[person1]["connections"][person2]:
                    del group[person1]["connections"][person2]
            else:
                del group[person1]["connections"][person2]

        if person1 in group[person2]["connections"]:
            if relation:
                group[person2]["connections"][person1].discard(relation)
                if not group[person2]["connections"][person1]:
                    del group[person2]["connections"][person1]
            else:
                del group[person2]["connections"][person1]

# Example usage
forget(my_group, "Jill", "John")
print(my_group["Jill"]["connections"]) 
print(my_group["John"]["connections"])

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
