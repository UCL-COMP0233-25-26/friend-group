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
def add_friend(a, b):
    people[a]["connections"][b] = "friend"
    people[b]["connections"][a] = "friend"

def add_partner(a, b):
    people[a]["connections"][b] = "partner"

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

def add_person(name, age, job, relations=None):
    """Add a new person with given info and optional relationships."""
    if name in people:
        print(f"{name} already exists.")
        return
    people[name] = {"age": age, "job": job, "connections": {}}
    if relations:
        for other, relation in relations.items():
            add_relation(name, other, relation)

def average_age():
    """Return the average age of all people."""
    ages = [info["age"] for info in people.values() if info["age"] is not None]
    return sum(ages) / len(ages) if ages else 0
