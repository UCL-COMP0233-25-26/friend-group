"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = [
    {"name": "Jill", "age": 26, "job": "biologist", "connections": 
        {"friend": ["Zalika"], "partner": ["John"], "landlord": None, "cousin": None, "tenant": None}},

    {"name": "Zalika", "age": 28, "job": "artist", "connections": 
        {"friend": ["Jill"], "partner": None, "landlord": ["Nash"], "cousin": None, "tenant": None}},

    {"name": "John", "age": 27, "job": "writer", "connections": 
        {"friend": None, "partner": ["Jill"], "landlord": None, "cousin": ["Nash"], "tenant": None}},

    {"name": "Nash", "age": 34, "job": "Chef", "connections": 
        {"friend": None, "partner": None, "landlord": None, "cousin": ["John"], "tenant": ["Zalika"]}}
    ]
