"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = {
    'Jill' : {
        'connections' : {
            'friends' : ['Zalika'],
            'partner' : ['John']
        },
        'occupation' : ['biologist'],
        'age' : 26
    },
    'John' : {
        'connections' : {
            'friends': [],
            'partner' : ['Jill']
        },
        'occupation' : ['writer'],
        'age' : 27
    },
    'Zalika' : {
        'connections' : {
            'friends' : ['Jill'],
            'partner' : []

        },
        'occupation' : ['artist'],
        'age' : 28
    },
}