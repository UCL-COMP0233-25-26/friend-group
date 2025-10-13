"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = "Muz_Alfie_branch"

group_data = {
    'Jill' : {'name': 'Jill', 
            'age': 26, 
            'job': 'biologist', 
            'relationships' : {
                'Zalika': 'friend',
                'John': 'partner'
                }
            },
    'Zalika' : {'name': 'Zalika', 
            'age': 28, 
            'job': 'artist', 
            'relationships' : {
                'Jill': 'friend',
                }
            },
    'John' : {'name': 'John', 
            'age': 27, 
            'job': 'writer', 
            'relationships' : {
                'Jill': 'partner',
                }
            },
    'Nash' : {'name': 'Nash', 
            'age': 34, 
            'job': 'chef', 
            'relationships' : {
                'Zalika': 'landlord',
                'John': 'cousin'
                }
            },
    }

print(group_data.get('Jill'))
