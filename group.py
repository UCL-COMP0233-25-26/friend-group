"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

# my_group =

class Person:
    def __init__(self, name, age, job=None):
        self.name = name
        self.age = age
        self.job = job
        self.connections = {}  # key: relation type, value: list of Person objects

    def add_connection(self, relation, person):
        if relation not in self.connections:
            self.connections[relation] = []
        self.connections[relation].append(person)

        # Ensure the reverse connection is added
        reverse_relation = relation  # Assuming the relation is symmetric
        if reverse_relation not in person.connections:
            person.connections[reverse_relation] = []
        person.connections[reverse_relation].append(self)

    def __repr__(self):
        return f"Person(name={self.name}, age={self.age}, job={self.job})"

jill = Person("Jill", 26, "biologist")
zalika = Person("Zalika", 28, "artist")
john = Person("John", 27, "writer")
nash = Person("Nash", 34, "chef")

jill.add_connection("friend", zalika)
jill.add_connection("partner", john)

zalika.add_connection("friend", jill)

john.add_connection("partner", jill)
john.add_connection("cousin", nash)

nash.add_connection("cousin", john)
nash.add_connection("landlord", zalika)

shangyu = Person("Shangyu", 22, "student")

zhenggang = Person("Zhenggang", 23, "student")

my_group = [shangyu,zhenggang]

zhenggang.add_connection("classmate", shangyu)

for person in [jill, zalika, john, nash, shangyu, zhenggang]:
    print(f"{person.name}'s connections:")
    for relation, people in person.connections.items():
        print(f"  {relation}: {[p.name for p in people]}")
    print()