"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = {
    "Jill": {
        "age": 26,
        "job": "biologist",
        "connections": {
            "friend": ["Zalika"],
            "partner": ["John"]
        }
    },
    "Zalika": {
        "age": 28,
        "job": "artist",
        "connections": {
            "friend": ["Jill"],
            "tenant": ["Nash"]
        }
    },
    "John": {
        "age": 27,
        "job": "writer",
        "connections": {
            "partner": ["Jill"],
            "cousin": ["Nash"]
        }
    },
    "Nash": {
        "age": 34,
        "job": "chef",
        "connections": {
            "cousin": ["John"],
            "landlord": ["Zalika"]
        }
    }
}

def forget(person1, person2):
    if person2 in my_group[person1]["connections"].get("friend", []):
        my_group[person1]["connections"]["friend"].remove(person2)
    if person1 in my_group[person2]["connections"].get("friend", []):
        my_group[person2]["connections"]["friend"].remove(person1)


def add_person(name, age, job, relations):
    my_group[name] = {
        "age" = age,
        "job" = job,
        "connections" = relations
    }

def aveerage_age():
    total = 0
    for person in my_group:
        total += total + my_group[person]["age"]
    return total / len(my_group)