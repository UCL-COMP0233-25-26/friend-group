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
    people[b]["connections"][a] = "partner"