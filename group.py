"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

class Person:
    def __init__(self, name , age, job=None):
        self.name = name
        self.age = age
        self.job= job
        self.connections = []

    def add_connection(self, other_person, relationship_type):
        """
        添加一个从自己指向另一个人的关系。Add a relationship from oneself to another person.
        """
        self.connections.append({
            "target": other_person,
            "type": relationship_type
        })

    def __repr__(self):
        return f"Person(name='{self.name}', age={self.age})"

# 1. 创建 Person 实例 Create a Person instance
jill = Person("Jill", 26, "Biologist")
zalika = Person("Zalika", 28, "Artist")
john = Person("John", 27, "Writer")
nash = Person("Nash", 34, "Chef")

# 2. 建立关系 Establish a relationship
jill.add_connection(zalika, "friend")
jill.add_connection(john, "partner")

zalika.add_connection(jill, "friend")

john.add_connection(jill, "partner")

nash.add_connection(john, "cousin")
nash.add_connection(zalika, "landlord")

# 3. 将所有对象放入一个字典中方便管理 Put all objects in a dictionary for easy management
people = {
    "Jill": jill,
    "Zalika": zalika,
    "John": john,
    "Nash": nash
}

print(jill.connections)