"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...
class member():
    def __init__(self, name:str, age:int, job:str, friends:dict):
        self.name = name
        self.age = age
        self.job = job
        self.friends = friends

class network():
    def __init__(self):
        self.members = {}

    def add_member(self, name:str, age:int, job:str, friends:dict):
        new_member = member(name,age,job,friends)

        self.members[name] = new_member

    def show_member(self, name):
        queried_member = self.members[name]

        if queried_member.friends:
            print(f"{name} is a {queried_member.job} aged {queried_member.age} ")
            for friend in queried_member.friends.keys():
                print(f"{name} is {friend}'s {queried_member.friends[friend]}")

        else:
            print(f"{name} has no relationships")
        
my_group = network()
my_group.add_member("Jill",26,"biologist",{"Zalika":"friend","John":"partner"})
my_group.add_member("Zalika",28,"artist",{"Jill":"friend"})
my_group.add_member("John",27,"writer",{"Jill":"partner"})
my_group.add_member("Nash",34,"chef",{"Zalika":"landlord"})

for name in my_group.members.keys():
    my_group.show_member(name)

'''
Jill is 26, a biologist and she is Zalika's friend and John's partner.
Zalika is 28, an artist, and Jill's friend
John is 27, a writer, and Jill's partner.
Nash is 34, a chef, John's cousin and Zalika's landlord.
'''