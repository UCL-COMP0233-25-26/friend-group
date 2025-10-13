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

print(my_group["XingyuLiu"]["job"])
for name, info in my_group.items():
    print(f"{name} is {info['age']} years old and works as {info['job']}.")

for name, info in my_group.items():
    print(f"{name}'s connections:")
    for relation, people in info["connections"].items():
        print(f"  {relation}: {', '.join(people)}")


ages = []
for person in my_group.values():
    ages.append(person["age"])
maximum_age = max(ages)
print(f"Maximum age in the group: {maximum_age}")

relation_numbers = []
for person in my_group.values():
    relation_numbers.append(len(person["connections"]))
average_relations = sum(relation_numbers) / len(relation_numbers)
print(f"Average number of relations: {average_relations}")

max_age_with_relation = max(person["age"] for person in my_group.values()
    if sum(len(names) for names in person["connections"].values()) > 0)
print(f"Maximum age with at least one relation: {max_age_with_relation}")   
    
max_age_with_friend = max(person["age"] for person in my_group.values()
    if "friend" in person["connections"])
print(f"Maximum age with at least one friend: {max_age_with_friend}")