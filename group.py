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
                "age": "28",
                "connections": {
                    "Camilo":"friend",
                    "Emma":"partner",
                    "Marguerite":"landlord",
                },
                "job":["Student"],
            },
    "Emma":
            {
                "age": "26",
                "connections": {
                    "Camilo":"cousin",
                    "Sam":"partner",
                },
                "job":[],
            },
    "Marguerite":
        {
            "age": "22",
            "connections": {
                "Sam":"tenant",
                "Camilo":"partner",
                "Emma":"cousin",
            },
            "job":["Student"]
        }
}

#x = "Camilo"

#print("These are the keys:",my_group.keys())
#print(f"These are the values for {x}",my_group.get(x))

#print(f"{x} has {len(my_group[x]["connections"])} connections")

#my_group["Marguerite"]["job"].append("baker")
#print(f"Marguerite's jobs are: {my_group["Marguerite"]["job"]}")



def max_age():
    #Method 1
    ages = [my_group[x]["age"] for x in my_group.keys()]
    print(max(ages))
    #Method 2
    #print([my_group[x]["age"] for x in my_group])

max_age()

def mean_friends():
    num_of_connections = [len(my_group[x]["connections"]) for x in my_group.keys()]
    total = 0
    for connections in num_of_connections:
        total += connections 
    mean_connection_number = total/len(my_group.keys())
    print(mean_connection_number)

mean_friends()

def max_age_conditional():
    num_of_connections = [len(my_group[x]["connections"]) for x in my_group.keys()]
    