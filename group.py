"""An example of how to represent a group of acquaintances in Python."""

def forget(person1, person2):
    if person1 in my_group:
        if "friendships" in my_group[person1]:
            my_group[person1]["friendships"].pop(person2, None)

def add_person(name, age, job, relations):
    my_group[name] = {
        "age": age,
        "job": job,
        "friendships": relations
    }

def average_age():
    total_age = 0
    for person in my_group.values():
        total_age += person ["age"]
        average_age = total_age / len(my_group)
    return average_age

my_group = {
            "Jill": {
                "age": 26,
                "job": "biologist",
                "friendships": {
                    "Zalika": "friend", 
                    "John": "partner"
                    }
                },
            
            "Zalika": {
                "age": 28,
                "job": "artist",
                "friendships": {
                    "Jill": "friend"
                    }
            },

            "John": {
                "age": 27,
                "job": "writer",
                "friendships": {
                    "Jill": "partner"
                }
            },

            "Nash": {
                "age": 34,
                "job": "chef",
                "friendships": {
                    "John": "cousin", 
                    "Zalika": "landlord"
                    }
            }
}

print(my_group)

# It allows people to have no jobs.
# It allows people to have no connections.
# It does bot assume connections are reciprocal.