"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = [
    {
        "name": "Jill",
        "age": 26,
        "job": "biologist",
        "connections": [
            {"type": "friend", "person": "Zalika"},
            {"type": "partner", "person": "John"},
        ],
    },
    {
        "name": "Zalika",
        "age": 28,
        "job": "artist",
        "connections": [
            {"type": "friend", "person": "Jill"},
        ],
    },
    {
        "name": "John",
        "age": 27,
        "job": "writer",
        "connections": [
            {"type": "partner", "person": "Jill"},
        ],
    },
    {
        "name": "Nash",
        "age": 34,
        "job": "chef",
        "connections": [
            {"type": "cousin", "person": "John"},
            {"type": "landlord", "person": "Zalika"},
        ],
    },
]


def add_person(name, age, job=None, relations=None):
    if relations is None:
        relations = []

    # checking if person already in group
    if name in my_group:
        print(f"{name} already exists in group")

    person = {"name": name, "age": age, "job": job, "connections": relations}

    my_group.append(person)

    # checking connections
    for relation in relations:
        rel_name = relation.get("person")
        if rel_name in my_group:
            # add reciprocal connection
            my_group[rel_name]["connections"].append(
                {"type": relation["type"], "person": name}
            )


def forget(person_1, person_2):
    for person in my_group:
        person["connections"]


def average_age(group):
    total_age = 0
    for person in group.values():
        sum(person["age"])

    avg_age = total_age / len(group)
    return avg_age
