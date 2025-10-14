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