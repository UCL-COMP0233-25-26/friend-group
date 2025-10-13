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