"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...


# group.py

group = {
    "chenchen33": {
        "age": 18,
        "job": "model",
        "connections": {
            "friend": ["yijunzhi, xinruisu"],
        }
    },
    "Yijunzhi": {
        "age": 188,
        "job": "security",
        "connections": {
            "friend": ["xinruisu, chenchen"]
        }
    },
    "xinruisu": {
        "age": 18,
        "job": "Writer",
        "connections": {
            "cousin": ["yijunzhi, chenchen"]
        }
    }
}

# --- Stretch Goal Functions ---

def forget(person1, person2):
    """
    Removes the connection between two people in the group.
    """
    # 如果 person1 存在
    if person1 in group:
        for relation, people in group[person1]["connections"].items():
            if person2 in people:
                people.remove(person2)

    # 如果 person2 存在（关系可能不是对称的）
    if person2 in group:
        for relation, people in group[person2]["connections"].items():
            if person1 in people:
                people.remove(person1)


def add_person(name, age, job=None, relations=None):
    """
    Adds a new person to the group.
    relations 应该是一个 dict，例如：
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

    forget("Yijunzhi", "xinruisui")
    print(group["Yijunzhi"])


