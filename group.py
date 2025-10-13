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

    def forget(self, other):
        """Remove all connections between self and other."""
        for relation, people in list(self.connections.items()):
            if other in people:
                people.remove(other)
                if not people:
                    del self.connections[relation]
        for relation, people in list(other.connections.items()):
            if self in people:
                people.remove(self)
                if not people:
                    del other.connections[relation]

    @staticmethod
    def add_person(group, name, age, job=None, relations=None):
        """
        Add a new person to the group.
        relations: list of tuples (relation, other_person)
        """
        new_person = Person(name, age, job)
        group.append(new_person)
        if relations:
            for relation, other_person in relations:
                new_person.add_connection(relation, other_person)
        return new_person

    @staticmethod
    def average_age(group):
        """Calculate the average age of the group."""
        if not group:
            return 0
        return sum(person.age for person in group) / len(group)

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

# 计算平均年龄
print("Average age:", Person.average_age(my_group))

for person in my_group:
    print(f"{person.name}'s connections:")
    for relation, people in person.connections.items():
        print(f"  {relation}: {[p.name for p in people]}")
    print()

# 忘记两个人之间的联系
zhenggang.forget(shangyu)

# 添加新人
lihua = Person.add_person(my_group, "LingFeng", 22, "engineer", [("friend", shangyu)])

# 计算平均年龄
print("Average age:", Person.average_age(my_group))

for person in my_group:
    print(f"{person.name}'s connections:")
    for relation, people in person.connections.items():
        print(f"  {relation}: {[p.name for p in people]}")
    print()