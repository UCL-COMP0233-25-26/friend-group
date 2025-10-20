"""An example of how to represent a group of acquaintances in Python."""
import json

def forget(person1, person2):
    if person1 in my_group:
        if "friendships" in my_group[person1]:
            my_group[person1]["friendships"].pop(person2, None)

def add_person(name, age, job, relations):
    if relations is None:
        relations = {}
    my_group[name] = {
        "age": age,
        "job": job,
        "friendships": relations
    }

def average_age():
    total_age = 0
    for person in my_group.values():
        total_age += person ["age"]
    return total_age / len(my_group) if my_group else 0

def comprehension_expressions():
    # maximum age
    max_age = max(person["age"] for person in my_group.values())
    print("Maximum age:", max_age)

    # average number of relations among members of the group
    total_relations = sum(len(person["friendships"]) for person in my_group.values())
    avg_relations = total_relations / len(my_group) if my_group else 0
    print("Average number of relations:", avg_relations)

    # maximum age of people in the group that have at least one relation
    people_with_relations = [person["age"] for person in my_group.values() if person["friendships"]]
    max_age_relation = max(people_with_relations) if people_with_relations else 0
    print("Maximum age of people who have at least one relation:", max_age_relation)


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

print("Group data:", my_group)
print("Average age:", average_age())
comprehension_expressions()

# Save the group to a JSON file
with open("my_group.json", "w") as file:
    json.dump(my_group, file, indent=4)
print("Group saved to 'my_group.json'.")

# Load the group back from the JSON file
with open("my_group.json", "r") as file:
    loaded_group = json.load(file)

print("\nGroup loaded from file:", loaded_group)

# Check if the loaded data is the same as the original
is_identical = my_group == loaded_group
print("\nIs loaded group identical to the original?", is_identical)

# It allows people to have no jobs.
# It allows people to have no connections.
# It does bot assume connections are reciprocal.