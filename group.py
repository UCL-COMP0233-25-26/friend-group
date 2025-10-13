"""An example of how to represent a group of acquaintances in Python."""


# Your code to go here...
my_group = {
    'Jill': {}, 
    'Zalika': {}, 
    'John': {},
    'Nash': {}
}

my_group['Jill'] = {
    'name': 'Jill',
    'age': 26,
    'job': 'biologist',
    'connections': []
}

my_group['Zalika'] = {
    'name': 'Zalika',
    'age': 28,
    'job': 'artist',
    'connections': []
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

my_group['Jill']['connections'] = [my_group['Zalika'], my_group['John']]
my_group['Zalika']['connections'] = [my_group['Jill']]
my_group['John']['connections'] = [my_group['John']]
my_group['Nash']['connections'] = [my_group['John'], my_group['Zalika']]

print(f'my group: {my_group}')