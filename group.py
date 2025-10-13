"""An example of how to represent a group of acquaintances in Python."""


# Your code to go here...
my_group = {
    'Jill': {}, 
    'Zalika': {}, 
    'John': {},
    'Nash': {}
}

my_group_list = ['Jill', 
    'Zalika',
    'John',
    'Nash']

my_group['Jill'] = {
    'name': 'Jill',
    'age': 26,
    'job': 'biologist',
    'connections': [my_group_list['Zalika'], my_group['John']]
}

my_group['Zalika'] = {
    'name': 'Zalika',
    'age': 28,
    'job': 'artist',
    'connections': [my_group['Jill']]
}

my_group['John'] = {
    'name': 'John',
    'age': 28,
    'job': 'writer',
    'connections': [my_group['Jill']]
}

my_group['Nash'] = {
    'name': 'Nash',
    'age': 34,
    'job': 'chef',
    'connections': [my_group['John'], my_group['Zalika']]
}

print(f'my group: {my_group}')