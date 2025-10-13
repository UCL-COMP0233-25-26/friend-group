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

# def people_stats(datset):
