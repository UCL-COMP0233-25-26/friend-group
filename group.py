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

