"""An example of how to represent a group of acquaintances in Python."""


initial_group = {
    "Jill": {
        "age": 26, 
        "job": "biologist", 
        "connections": {
            "Zalika": "friend", 
            "John": "partner"
            }},
    "Zalika": {
        "age": 28,
        "job": "artist",
        "connections": {
            "Jill": "friend"}},        
    "John": {
        "age": 27,
        "job": "writer",
        "connections": {
            "Jill": "partner",
            "Nash": "landlord"}},
    "Nash": {
        "age": 34,
        "job": "chef",
        "connections": {
            "John": "cousin",
            "Zalika": "tenant"}}}

class Group:
    def __init__(self, initial_group):
        self.group = initial_group # sets up initial state
    
    def add_person(self, name, age, job):
        self.group[name] = {
            "age": age,
            "job": job,
            "connections": {}
        }
    def add_connection(self, name1, name2, relationship):
        self.group[name1]["connections"][name2] = relationship # this currently only works for one-way connections


my_group = Group(initial_group)


## Test add_person and add_connection
my_group.add_person("Bob", 22, None)
my_group.add_connection("Bob","Jill", "Teacher")
print(my_group.group)
