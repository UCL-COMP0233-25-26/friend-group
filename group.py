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

