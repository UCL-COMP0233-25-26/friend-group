"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = {
    "XingyuLiu": {
        "age": 22,
        "job": "student",
        "connections": {
            "friend": ["MiaoSu"],
            "partner": ["Natasha"]
        }
    },
    "MiaoSu": {
        "age": 22,
        "job": "student",
        "connections": {
            "friend": ["Natasha"]
        }
    },
    "Natasha": {
        "age": 25,
        "job": "student",
        "connections": {
            "partner": ["MiaoSu"],
            "sister": ["XingyuLiu"]
        }
    },
    
}

for person in my_group:
    print(person)
max_age = max(person["age"] for person in my_group.values())
print(f"The oldest person: {max_age}")

average_number_of_connections = sum(len(person["connections"]) for person in my_group.values()) / len(my_group)
print("The average number of connections:" , average_number_of_connections)

max_age_with_relation = max(person["age"] for person in my_group.values() if any(len(names) > 0 for names in person["connections"]))
print("The oldest person with at least one partner:", max_age_with_relation)

max_age_with_friend = max(person["age"] for person in my_group.values() if "friend" in person["connections"])
print("The oldest person with at least one friend:", max_age_with_friend)