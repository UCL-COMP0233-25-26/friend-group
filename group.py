"""An example of how to represent a group of acquaintances in Python."""


my_group = {
    "Jill": {
        "age": 26,
        "job": "biologist",
        "connections": {
            "Zalika": "friend",
            "John": "partner"
        }
    },
    "Zalika": {
        "age": 28,
        "job": "artist", 
        "connections": {
            "Jill": "friend",
            "Nash": "tenant"  
        }
    },
    "John": {
        "age": 27,
        "job": "writer",
        "connections": {
            "Jill": "partner",
            "Nash": "cousin"
        }
    },
    "Nash": {
        "age": 34,
        "job": "chef",
        "connections": {
            "John": "cousin",
            "Zalika": "landlord"
        }
    }
}


