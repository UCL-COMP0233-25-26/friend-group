"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = [
    {
        "name": "Jill",
        "age": 26,
        "job": "biologist",
        "connections": [
            {"type": "friend", "person": "Zalika"},
            {"type": "partner", "person": "John"},
        ],
    },
    {
        "name": "Zalika",
        "age": 28,
        "job": "artist",
        "connections": [
            {"type": "friend", "person": "Jill"},
        ],
    },
    {
        "name": "John",
        "age": 27,
        "job": "writer",
        "connections": [
            {"type": "partner", "person": "Jill"},
        ],
    },
    {
        "name": "Nash",
        "age": 34,
        "job": "chef",
        "connections": [
            {"type": "cousin", "person": "John"},
            {"type": "landlord", "person": "Zalika"},
        ],
    },
]


def add_person(name, age, job=None, relations=None):
    print(f"adding {name}")
    if relations is None:
        relations = []

    # checking if person already in group
    if name in my_group:
        print(f"{name} already exists in group")

    person = {"name": name, "age": age, "job": job, "connections": relations}

    my_group.append(person)
    print(f"{name} has been added to the group")

    # checking connections
    for conn in relations:
        conn_name = conn.get("person")
        conn_type = conn.get("type")

        for existing_person in my_group:
            if existing_person["name"] == conn_name:
                existing_person["connections"].append(
                    {"type": conn_type, "person": name}
                )
                break


def forget(group, person_1, person_2):
    person_1_connections = []
    person_2_connections = []
    for person in group:
        if person["name"] == person_1:
            person_1_connections = person["connections"]
        if person["name"] == person_2:
            person_2_connections = person["connections"]

    print(f"{person_1}'s relations are: {person_1_connections}")
    print(f"{person_2}'s relaitions are: {person_2_connections}")

    # assuming no one way connections
    for connection in person_1_connections:
        if connection["person"] == person_2:
            person_1_connections.remove(connection)
            print(f"{person_1}'s new relations are:  {person_1_connections}")
    for connection in person_2_connections:
        if connection["person"] == person_1:
            person_2_connections.remove(connection)
            print(f"{person_2}'s new relations are:  {person_2_connections}")

    for person in group:
        if person["name"] == person_1:
            person["connections"] = person_1_connections
        if person["name"] == person_2:
            person["connections"] = person_2_connections
        break

    print(f"{person_1} and {person_2} have forgotten each other.")


def average_age(group):
    total_age = 0
    for person in group:
        total_age += person["age"]

    avg_age = total_age / len(group)
    return avg_age


# running functions
def run_functions():
    # 1. add person function
    print("1. Adding Alex to the group")
    add_person(
        name="Alex",
        age=33,
        job="chiropractor",
        relations=[{"type": "partner", "person": "Nash"}],
    )
    print("The group is now: ")
    for person in my_group:
        print(person)

    # 2. forget function
    print("\n\n\n2. John and Jill forget each other")
    forget(group=my_group, person_1="John", person_2="Jill")

    # 3. average age function
    print(f"\n\n\nThe average age of the group is {average_age(my_group)}")

    print("\n\n\nThe final group is: ")
    for person in my_group:
        print(person)


run_functions()
