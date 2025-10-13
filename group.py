"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = [
    {"name": "Jill", "age": 26, "job": "biologist", "connect": {
        "friends": ["Zalika"], "partner": ["John"], "landlord": [None], "cousin": [None], "tenant": [None]
        }},
    {"name": "Zalika", "age": 28, "job": "artist", "connect": {
        "friends": ["Jill"], "partner": [None], "landlord": ["Nash"], "cousin": [None], "tenant": [None]
        }}
    {"name": "John", "age": 27, "job": "writer", "connect": {
        "friends": [None], "partner": ["Jill"], "landlord": [None], "cousin": ["Nash"], "tenant": [None]
        }},
    {"name": "Nash", "age": 34, "job": "Chef", "connect": {
        "friends": [None], "partner": [None], "landlord": [None], "cousin": ["John"], "tenant": ["Zalika"]
        }}
    ]
