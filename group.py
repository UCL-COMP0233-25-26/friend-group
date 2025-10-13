"""An example of how to represent a group of acquaintances in Python."""

my_group = {
            "Jill": {
                "age": 26,
                "job": "biologist",
                "friendships": {
                    "Zalika": "friend", 
                    "John": "partner"
                    }
                },
            
            "Zalika": {
                "age": 28,
                "job": "artist",
                "friendships": {
                    "Jill": "friend"
                    }
            },

            "John": {
                "age": 27,
                "job": "writer",
                "friendships": {
                    "Jill": "partner"
                }
            },

            "Nash": {
                "age": 34,
                "job": "chef",
                "friendships": {
                    "John": "cousin", 
                    "Zalika": "landlord"
                    }
            }
}

print(my_group)

# It allows people to have no jobs.
# It allows people to have no connections.
# It does bot assume connections are reciprocal.