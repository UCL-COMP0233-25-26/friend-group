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



add_person("Jill", 26, "biologist")
add_person("Zalika", 28, "artist")
add_person("John", 27, "writer")
add_person("Nash", 34, "chef")


add_connection("Jill", "Zalika", "friend")
add_connection("Jill", "John", "partner")
add_connection("Zalika", "Jill", "friend")   
add_connection("John", "Jill", "partner")
add_connection("Nash", "John", "cousin")
add_connection("Nash", "Zalika", "landlord")

print(my_group)




