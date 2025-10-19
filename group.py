"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...


# group.py

group = {
    "chenchen33": {
        "age": 18,
        "job": "model",
        "connections": {
            "friend": ["yijunzhi", "xinruisu"]
        }
    },
    "yijunzhi": {
        "age": 188,
        "job": "security",
        "connections": {
            "friend": ["xinruisu", "chenchen33"]
        }
    },
    "xinruisu": {
        "age": 18,
        "job": "Writer",
        "connections": {
            "cousin": ["yijunzhi", "chenchen33"]
        }
    }
}

# --- Stretch Goal Functions ---

def forget(person1, person2):
    """
    Removes the connection between two people in the group.
    """
    
    if person1 in group:
        for relation, people in group[person1]["connections"].items():
            if person2 in people:
                people.remove(person2)

   
    if person2 in group:
        for relation, people in group[person2]["connections"].items():
            if person1 in people:
                people.remove(person1)


def add_person(name, age, job=None, relations=None):
    """
    Adds a new person to the group.
    {"friend": ["Jill"], "colleague": ["John"]}
    """
    if relations is None:
        relations = {}

    group[name] = {
        "age": age,
        "job": job,
        "connections": relations
    }


def average_age():
    """
    Calculates the mean age for the group.
    """
    ages = [info["age"] for info in group.values()]
    return sum(ages) / len(ages) if ages else 0



if __name__ == "__main__":
    print("Average age:", average_age())

    add_person("new_friend", 22, "student", {"friend": ["chenchen33"]})
    print(group["new_friend"])

    forget("yijunzhi", "xinruisu")
    print(group["yijunzhi"])

#max age
max_age = max([person["age"] for person in group.values()])
print("Maximum age:", max_age)

#average (mean) number of relations
avg_relations = sum(len(p["connections"]) for p in group.values()) / len(group)
print("Average number of relation types per person:", avg_relations)

#the maximum age of people in the group that have at least one relation
max_age_with_relation = max(
    [p["age"] for p in group.values() if len(p["connections"]) > 0]
)
print("Max age (has at least one relation):", max_age_with_relation)

 #the maximum age of people in the group that have at least one friend
max_age_with_friend = max(
    [p["age"] for p in group.values() if "friend" in p["connections"]]
)
print("Max age (has at least one friend):", max_age_with_friend)
