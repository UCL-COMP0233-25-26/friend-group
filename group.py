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

# print(f'my group: {my_group}')

def forget(person1, person2):
    my_group[person1]['connections'].remove(my_group[person2])
    return my_group

my_group = forget('Jill', 'Zalika')

# print(my_group['Jill'])

def add_person(name, age, job, relations):
    my_group.update({name: {}})
    my_group[name] = {
        'name': name,
        'age': age,
        'job': job,
        'relations': [my_group[relation] for relation in relations]
    }
    return my_group

my_group = add_person(name='david', age=27, job='baker', relations=['Jill', 'John'])

# print(my_group['david'])

def average_age():
    total_age = 0
    people = 0
    for person in my_group:
        total_age += my_group[person]['age']
        people += 1
    return float(total_age / people)

print(average_age())
