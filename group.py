"""An example of how to represent a group of acquaintances in Python."""


 
my_group = {}


def add_person(name, age, job=None, connections=None):

    if connections is None:
        connections = {}  

    my_group[name] = {
        "age": age,
        "job": job,
        "connections": connections
    }

def add_connection(person1, person2, relation):

    if person1 not in my_group or person2 not in my_group:
        print("Please add both people first")
        return

  
    my_group[person1]["connections"][person2] = relation

    if relation.lower() == "friend":
        if "connections" not in my_group[person2]:
            my_group[person2]["connections"] = {}
        my_group[person2]["connections"][person1] = "friend"



my_group = {
    "Logic": {"age": 23, "job": "student", "connections": {}},
    "Richard": {"age": 24, "job": "student", "connections": {}},
    "Tom": {"age": 23, "job": None, "connections": {}},
    "Jerry": {"age": 40, "job": "software engineer", "connections": {}}
}

add_connection("Logic", "Richard", "son")
add_connection("Richard", "Logic", "father")
add_connection("Tom", "Jerry", "friend")

print(my_group)




