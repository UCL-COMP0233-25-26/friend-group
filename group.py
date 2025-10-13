"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = {
    "Jill": {
        "age": 26,
        "job": "biologist",
        "connections": [
            {"person": "Zalika", "relationship": "friend"},
            {"person": "John", "relationship": "partner"}
        ]
    },
    "Zalika": {
        "age": 28,
        "job": "artist",
        "connections": [
            {"person": "Jill", "relationship": "friend"},
            {"person": "Nash", "relationship": "tenant"}  # optional extra connection
        ]
    },
    "John": {
        "age": 27,
        "job": "writer",
        "connections": [
            {"person": "Jill", "relationship": "partner"},
            {"person": "Nash", "relationship": "cousin"}
        ]
    },
    "Nash": {
        "age": 34,
        "job": "chef",
        "connections": [
            {"person": "John", "relationship": "cousin"},
            {"person": "Zalika", "relationship": "landlord"}
        ]
    }
}

### Questions
#- Does it allow people who have no job?
#yes, just set the job to None or an empty string.

#- Does it allow people with no connections?
#yes, just leave the connections list empty.

#- Does it assume that connections are always reciprocal (e.g. if A is B's friend, does Bautomatically consider A a friend too?)
#no, connections are one-way and reciprocity is not enforced.
