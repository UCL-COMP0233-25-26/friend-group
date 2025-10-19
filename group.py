"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...
import json

my_group = {
    'Jill' : {
        'connections' : {
            'friends' : ['Zalika'],
            'partner' : ['John'],
            'cousins' : [],
            'landlord_tenant' : []
        },
        'occupation' : ['biologist'],
        'age' : 26
    },
    'John' : {
        'connections' : {
            'friends': [],
            'partner' : ['Jill'],
            'cousins' : [],
            'landlord_tenant' : []
        },
        'occupation' : ['writer'],
        'age' : 27
    },
    'Zalika' : {
        'connections' : {
            'friends' : ['Jill'],
            'partner' : [],
            'cousins' : [],
            'landlord_tenant' : []

        },
        'occupation' : ['artist'],
        'age' : 28
    },
    'Nash' : {
        'connections' : {
            'friends' : [],
            'partner' : [],
            'cousins' : ['John'],
            'landlord_tenant' : ['Zalika']        
        },
        'occupation' : ['chef'],
        'age' : 34
    },
}

def info_update_relationship(group_name, person_1, person_2, relationship_type):
    group_name[person_1]['connections'][relationship_type].append(person_2)
    group_name[person_2]['connections'][relationship_type].append(person_1)
    return None

info_update_relationship(my_group, 'Jill', 'Nash', 'friends')
# print(my_group)

ages = [my_group[person]['age'] for person in my_group]
max_age = max(ages)

for person in my_group:
    if my_group[person]['age'] == max_age:
        oldest_person = person

# print(f'The oldest person is {max_age} and this person is {oldest_person} ')

relations_counts = [sum(len(x) for x in my_group[person]['connections'].values()) for person in my_group]
mean_relations = sum(relations_counts) / len(relations_counts)
# print(f'The average number of relations is {mean_relations}')

ages_with_relations = [my_group[person]['age'] for person in my_group if sum(len(x) for x in my_group[person]['connections'].values()) >= 1]
max_age_with_relations = max(ages_with_relations)
# print(f'The oldest person with at least one relation is {max_age_with_relations} years old.')

ages_with_friends = [my_group[person]['age'] for person in my_group if sum(len(x) for x in my_group[person]['connections']['friends']) >= 1]
max_age_with_friends = max(ages_with_friends)
# print(f'The oldest person with at least one friend is {max_age_with_friends} years old.')

json_string = json.dumps(my_group)

print (my_group)
print (json_string)

with open('my_group_json_version.json', 'w') as f:
    f.write(json_string)