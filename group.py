group = {
    "Jill": {
        "age": 26,
        "job": "biologist",
        "relations": {
            "Zalika": "friend",
            "John": "partner"
        }
    },
    "Zalika": {
        "age": 28,
        "job": "artist",
        "relations": {
            "Jill": "friend"
        }
    },
    "John": {
        "age": 27,
        "job": "writer",
        "relations": {
            "Jill": "partner"
        }
    },
    "Nash": {
        "age": 34,
        "job": "chef",
        "relations": {
            "John": "cousin",
            "Zalika": "landlord"
        }
    }
}


# 1. Maximum age of people in the group
max_age = max(person["age"] for person in group.values())
print("Maximum age:", max_age)

# 2. Average number of relations among members of the group
avg_relations = sum(len(person["relations"]) for person in group.values()) / len(group)
print("Average number of relations:", avg_relations)

# 3. Maximum age of people with at least one relation
max_age_with_relations = max(
    (person["age"] for person in group.values() if person["relations"]),
    default=None
)
print("Maximum age (with at least one relation):", max_age_with_relations)

# 4. Maximum age of people that have at least one friend
max_age_with_friend = max(
    (
        person["age"]
        for person in group.values()
        if any(rel == "friend" for rel in person["relations"].values())
    ),
    default=None
)
print("Maximum age (with at least one friend):", max_age_with_friend)