"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...
class Friend:
    def __init__(self, name: str, age: int, connections: dict, job= None):
        self.name = name
        self.age = age
        self.connections = connections
        self.job = job
        return
    def __repr__(self):
        return (f"{self.name} is {self.age}, a {self.job} and has these connections: {self.connections}")
    
Jill = Friend(name = 'Jill', 
              age = 26, 
              job = 'biologist', 
              connections = {'friend': 'Zalika',
                             'partner': 'John'})
Zalika = Friend(name = 'Zalika', 
              age = 28, 
              job = 'artist', 
              connections = {'friend': 'Jill'})
John = Friend(name = 'John', 
              age = 27, 
              job = 'writer', 
              connections = {'partner': 'Jill'})
Nash = Friend(name = 'Nash', 
              age = 34, 
              job = 'chef', 
              connections = {'cousin': 'John',
                             'landlord': 'Zalika'})
my_group = [Jill, Zalika, John, Nash]
for friend in my_group:
    print(friend)