"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = {
    "Camilo":
        {
            "age": "21",
            "connections": {
                "Sam":"friend",
                "Marguerite":"partner",
                "Emma":"cousin",
            },
            "job":["Student"]
        },
    "Sam":
            {
                "age": "21",
                "connections": {
                    "Camilo":"friend",
                    "Emma":"partner",
                    "Marguerite":"landlord",
                },
                "job":["Student"],
            },
    "Emma":
            {
                "age": "21",
                "connections": {
                    "Camilo":"cousin",
                    "Sam":"partner",
                },
                "job":[],
            },
    "Marguerite":
        {
            "age": "21",
            "connections": {
                "Sam":"tenant",
                "Camilo":"partner",
                "Emma":"cousin",
            },
            "job":["Student"]
        }
}

x = "Camilo"

print("These are the keys:",my_group.keys())
print(f"These are the values for {x}",my_group.get(x))

print(f"{x} has {len(my_group[x]["connections"])} connections")

my_group["Marguerite"]["job"].append("baker")
print(f"Marguerite's jobs are: {my_group["Marguerite"]["job"]}")