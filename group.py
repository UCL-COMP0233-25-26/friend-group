"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group ={
    'Jill' : {
        'age' : 26,
        'job' : ['biologist'],
        'relations': {
            'Zalika' : 'friend',
            'John' : 'partner'
        }
    },
    'Zalika' : {
        'age' : 28,
        'job' : ['artist'],
        'relations': {
            'Jill' : 'friend'
        }
    },
    'John' : {
        'age' : 27,
        'job' : ['writer'],
        'relations': {
            'Jill' : 'partner'
        }
    },
    'Nash' : {
        'age' : 34,
        'job' : ['chef'],
        'relations': {
            'John' : 'cousin',
            'Zalika' : 'landlord'
        }
    },
}

#111


def forget(person1, person2):
    my_group[person1]['relations'].pop(person2)
    print(f"{person1} and {person2} are no longer connected.")

def add_person(name, age, job, relations):
    my_group[name] = {
        'age' : age,
        'job' : job,
        'relations': relations
    }
    print(f"{name} has been added to the group.")

def average_age():
    total_age = 0
    for person in my_group.values():
        total_age += person['age']
    
    mean_age = total_age / len(my_group)
    return mean_age

def print_one_person(name):
    person = my_group.get(name)
    if person:
        print("\n--- Person Details ---")
        print(f"Name: {name}")
        print(f"Age: {person['age']}")
        print(f"Job:")
        for j in person['job']:
            print(f"  {j}")
        print("Relations:")
        for relation, relation_type in person['relations'].items():
            print(f"  {relation}: {relation_type}")
    else:
        print(f"{name} is not in the group.")


'''print(average_age())
print_one_person('Jill')
add_person('Alice', 30, ['engineer'], {'Jill': 'colleague'})
print_one_person('Alice')'''

def max_age():
    max = 0
    for person in my_group.values():
        if person['age'] > max:
            max = person['age']
    return max

def relation_count(name):
    person = my_group[name]
    if person:
        return len(person['relations'])
    else:
        return 0

def average_relation():
    total = 0
    for person in my_group.keys():
        total = total + relation_count(person)
    return total / len(my_group)

def oldest_with_at_least_one_relation():
    max = 0
    for person in my_group.values():
        if person['relations'] and person['age'] > max:
            max = person['age']
    return max

def oldest_with_at_least_one_friend():
    max = 0
    for person in my_group.values():
        has_friend = False
        for relation_type in person['relations'].values():
            if relation_type == 'friend':
                has_friend = True
                break
        if has_friend and person['age'] > max:
            max = person['age']
    return max

print(max_age())
print(average_relation())
print(oldest_with_at_least_one_relation())
print(oldest_with_at_least_one_friend())