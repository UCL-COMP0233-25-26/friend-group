"""An example of how to represent a group of acquaintances in Python."""

class Group:
    def __init__(self, people):
        self.people = people

    def __str__(self):
        group_str = ""
        for person in self.people:
            article = "an" if person.job and person.job[0].lower() in "aeiou" else "a"
            person_str = f"{person.name} is {person.age}, {article} {person.job}"
            for relationship in person.relationships:
                person_str += f" and {person.pronoun} is {relationship.name}'s {relationship.relation}"
            group_str += f"{person_str}\n"
        return group_str


class Person:
    def __init__(self, name, age, job, pronoun, relationships):
        self.name = name
        self.age = age
        self.job = job
        self.pronoun = pronoun
        self.relationships = relationships


class Relationship:
    def __init__(self, name, relation):
        self.name = name
        self.relation = relation

jill_relationships = [Relationship('Zalika', 'friend'), Relationship('John', 'partner')]
zalika_relationships = [Relationship('Jill', 'friend')]
john_relationships = [Relationship('Jill', 'partner')]
nash_relationships = [Relationship('John', 'cousin'), Relationship('Zalika', 'landlord')]

jill = Person('Jill', 26, 'biologist', 'she', jill_relationships)
zalika = Person('Zalika', 28, 'artist', 'she', zalika_relationships)
john = Person('John', 27, 'writer', 'he', john_relationships)
nash = Person('Nash', 34, 'chef', 'he', nash_relationships)

my_group = Group([jill, zalika, john, nash])
print(my_group)                                 

# Jill is 26, a biologist and she is Zalika's friend and she is John's partner
# Zalika is 28, an artist and she is Jill's friend
# John is 27, a writer and he is Jill's partner
# Nash is 34, a chef and he is John's cousin and he is Zalika's landlord

people = my_group.people

max_age_in_group = max(p.age for p in people)
print(f"The maximum age of people in the group: {max_age_in_group}") 
# The maximum age of people in the group: 34

total_people = len(my_group.people)
total_number_of_relations = sum(len(p.relationships) for p in people)
mean_number_of_relations = total_people / total_number_of_relations
print(f"The average (mean) number of relations among members of the group: {mean_number_of_relations}") 
# The average (mean) number of relations among members of the group: 0.6666666666666666

all_people_with_at_least_one_relation = [p for p in people if len(p.relationships) > 0]
maximum_age_of_people_with_at_least_one_relation = max(p.age for p in all_people_with_at_least_one_relation)
print(f"The maximum age of people in the group that have at least one relation: {maximum_age_of_people_with_at_least_one_relation}") 
# The maximum age of people in the group that have at least one relation: 34

all_people_with_at_least_one_friend = [p for p in people if any(r for r in p.relationships if r.relation == "friend" )]
maximum_age_of_people_with_at_least_one_friend = max(p.age for p in all_people_with_at_least_one_friend)
print(f"The maximum age of people in the group that have at least one friend: {maximum_age_of_people_with_at_least_one_friend}")
# The maximum age of people in the group that have at least one friend: 28)