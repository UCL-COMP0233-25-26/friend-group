"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...
class member():
    def __init__(self, name:str, age:int, job:str, relations:dict):
        self.name = name
        self.age = age
        self.job = job
        self.relations = relations

class network():
    def __init__(self):
        self.members = {}

    def add_person(self, name:str, age:int, job:str, relations:dict):
        new_member = member(name,age,job,relations)

        self.members[name] = new_member

    def show_member(self, name):
        queried_member = self.members[name]

        if queried_member.relations:
            print(f"{name} is a {queried_member.job} aged {queried_member.age} ")
            for friend in queried_member.relations.keys():
                print(f"{name} is {friend}'s {queried_member.relations[friend]}")

        else:
            print(f"{name} has no relationships")

    def forget(self,name_1:str,name_2:str):
        person_1 = self.members[name_1]
        person_2 = self.members[name_2]

        if name_2 in person_1.relations.keys():
            person_1.relations.pop(name_2)

        if name_1 in person_2.relations.keys():
            person_2.relations.pop(name_1)

    def average_age(self):
        sum_age = 0
        for person in self.members.values():
            sum_age += person.age
        return (sum_age/len(self.members))

    

my_group = network()
my_group.add_person("Jill",26,"biologist",{"Zalika":"friend","John":"partner"})
my_group.add_person("Zalika",28,"artist",{"Jill":"friend"})
my_group.add_person("John",27,"writer",{"Jill":"partner"})
my_group.add_person("Nash",34,"chef",{"Zalika":"landlord"})


#examples
for name in my_group.members.keys():
    my_group.show_member(name)

print(my_group.average_age())

my_group.forget("Jill","John")
for name in my_group.members.keys():
    my_group.show_member(name)