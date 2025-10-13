"""An example of how to represent a group of acquaintances in Python."""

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


def max_age(group=my_group):
    # finds the maximum age of a given group of peopel
    max_age = 0
    for person in group:
        if person["age"] > max_age:
            max_age = person["age"]

    print(f"The maximum age of the group is {max_age}")


def average_relations(group=my_group):
    total_number_of_relations = 0

    for person in group:
        total_number_of_relations += len(person["connections"])

    avg_relations = total_number_of_relations / len(group)
    print(f"The average number of relations in the group is {avg_relations}")


def max_age_enhanced(group=my_group):
    # finds the maximum age of people in the group that have at least one relation

    people_with_relations = []

    for person in group:
        if person["connections"]:
            people_with_relations.append(person["name"])

    max_age = 0

    for pwr in people_with_relations:
        for p in group:
            if p["name"] == pwr and p["age"] > max_age:
                max_age = p["age"]

    print(
        f"The maximum age of people in the group that have at least one relation is {max_age}"
    )


def max_age_friends(group=my_group):
    # finds the maximum age of people in the group that have at least one friend
    people_with_friends = []

    for person in group:
        if person["connections"]:
            for conn in person["connections"]:
                if conn["type"] == "friend":
                    people_with_friends.append(person["name"])

    max_age = 0

    for pwf in people_with_friends:
        for p in group:
            if p["name"] == pwf and p["age"] > max_age:
                max_age = p["age"]

    print(
        f"The maximum age of people in the group that have at least one friendd is {max_age}"
    )


def summarise(group=my_group):
    # 1. Maximum age
    max_age(group=group)

    # 2. average number of relations
    average_relations(group=my_group)

    # 3. maximum age of people in the group that have at least one relation
    max_age_enhanced(group=my_group)

    # 4. maximum age of people in the group that have at least one friend
    max_age_friends(group=my_group)


summarise(group=my_group)
