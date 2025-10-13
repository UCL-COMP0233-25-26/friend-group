"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

people = {
    "Jill": {
        "age": 26,
        "job": "biologist",
        "connections": {"Zalika": "friend", "John": "partner"}
    },
    "Zalika": {
        "age": 28,
        "job": "artist",
        "connections": {"Jill": "friend"}
    },
    "John": {
        "age": 27,
        "job": "writer",
        "connections": {"Jill": "partner"}
    },
    "Nash": {
        "age": 34,
        "job": "chef",
        "connections": {"John": "cousin", "Zalika": "landlord"}
    }
}

### Questions
#- Does it allow people who have no job?
#yes, just set the job to None or an empty string.

#- Does it allow people with no connections?
#yes, just leave the connections list empty.

#- Does it assume that connections are always reciprocal (e.g. if A is B's friend, does Bautomatically consider A a friend too?)
#no, connections are one-way and reciprocity is not enforced.

def forget(person1, person2):
    """Remove connection between two people, both directions if symmetric."""
    if person1 in people and person2 in people[person1]["connections"]:
        del people[person1]["connections"][person2]
    if person2 in people and person1 in people[person2]["connections"]:
        del people[person2]["connections"][person1]

def add_person(name, age, job = None, relations = None):
    if name in people:
        print(f"{name} already exists in the group.")
        return

    people[name] = {
        "age": age,
        "job": job,
        "connections": relations.copy() if relations else {}
    }

def average_age():
    if len(people) == 0:
        return 0
    total_age = sum(person["age"] for person in people.values())
    return total_age / len(people)

maximum_age = max(person["age"] for person in people.values()) if people else 0
print(f"Maximum age in group: {maximum_age}")

avg_relations = sum(len(person["connections"]) for person in people.values()) / len(people) if people else 0
print(f"Average number of relations: {avg_relations:.2f}")

maximum_age_relations = max((person["age"] for person in people.values() if person["connections"]),default=None)
print(f"Maximum age of people that have at least one relation: {maximum_age_relations}")

maximum_age_friends = max((person["age"] for person in people.values() if "friend" in person["connections"].values()), default=None)
print(f"Maximum age of people that have at least one friend: {maximum_age_friends}")
