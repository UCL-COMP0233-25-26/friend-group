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
        """
        Add person to the network with their name, age and job. Initialise a dictionary for connections
        """

        self.group[name] = {
            "age": age,
            "job": job,
            "connections": {}
        }

    def add_connection(self, name1, name2, relationship, reciprocal=True):
        """
        Create additional connection between name1 and name2.
        Inputs:
        name1: person 1
        name2: person 2
        relationship: name2's relationship to name 1
        reciprocal:
            If true, the relationship between name1 and name2 are the same e.g., friend, and will be added automatically
            If false, only add the specified one-way relationship 
            If a specified string, add name1's relationship to name2
        """

        # Add specified one-way relationship
        self.group[name1]["connections"][name2] = relationship 

        # Add (or not add) reciprocal relationship
        if reciprocal == True:
            self.group[name2]["connections"][name1] = relationship
        elif reciprocal == False:
            pass
        else:
            self.group[name2]["connections"][name1] = reciprocal

my_group = Group(initial_group)


## Test add_person and add_connection
my_group.add_person("Bob", 32, None)
my_group.add_connection("Bob","Jill", "Teacher", False)

## Additional tests for add_connection
my_group.add_connection("Bob","Nash","Friend")
my_group.add_connection("Bob", "John", "Younger Brother", "Older Brother")
print(my_group.group)