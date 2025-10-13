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

def forget(person1, person2):
    """Remove the connection between two people."""
    if person2 in my_group[person1]["connections"]:
        del my_group[person1]["connections"][person2]
    if person1 in my_group[person2]["connections"]:
        del my_group[person2]["connections"][person1]


def add_person(name, age, job, relations=None):
    """Add a new person with given characteristics."""
    if relations is None:
        relations = {}
    my_group[name] = {
        "age": age,
        "job": job,
        "connections": relations
    }


def average_age():
    """Calculate and return the average age in the group."""
    total_age = sum(person["age"] for person in my_group.values())
    return total_age / len(my_group)

