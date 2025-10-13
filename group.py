"""An example of how to represent a group of acquaintances in Python."""

my_group = {
    "Jill":{
        "Age":{26}, 
        "Job": {"Biologist"},
        "Relationships":{
            "Friend":{
                ["Zalika"]
            },
            "Partner":{
                ["John"]
            },
            "Cousin":{
                [None]

            },
            "Landlord":{
                [None]
            }

        },
    }, 
    "Zalika":{
        "Age":{28}, 
        "Job": {"Artist"},
        "Relationships":{
            "Friend":{
                ["Jill", "Zalika", "John", "Nash"]
            },
            "Partner":{
                [None]
            },
            "Cousin":{
                [None]
            }, 
            "Landlord":{
                ["Nash"]
            }                      
        },
    },

    "John":{
        "Age":{28}, 
        "Job": {"writer"},
        "Relationships":{
            "Friend":{
                [None]
            },
            "Partner":{
                ["Jill"]
            },
            "Cousin":{
                ["Nash"]
            },
            "Landlord":{
                [None]
            } 
        },
    },

    "Nash":{
        "Age":{34}, 
        "Job": {"chef"},
        "Relationships":{
            "Friend":{
                [None]
            },
            "Partner":{
                ["Jill"]
            },
            "Cousin":{
                ["John"]
            },
            "Landlord":{
                [None]
            } 
        },
    },

}