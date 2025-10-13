"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = {
    'Jill' : {
        'exists' : {
            'friend' : 'Zalika'
            'partner' : 'John'
        },
        'occupation' : ['biologist'],
        'age' : 26
    },
    'John' : {
        'exists' : {
            'partner' : 'Jill'
        },
        'occupation' : ['writer'],
        'age' : 27
    },
    'Zalika' : {
        'exists' : {
            'friend' : 'Jill'
        },
        'occupation' : ['artist'],
        'age' : 28
    },
}