"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

from collections import defaultdict

def make_group():
    
    return {
        "people": {},              # name -> {"age": int, "job": Optional[str]}
        "links": defaultdict(list) # name -> List[{"to": str, "type": str}]
    }

def add_person(G, name, age, job=None):
    G["people"][name] = {"age": age, "job": job}
    G["links"].setdefault(name, [])
    return G

def connect(G, a, relation, b, reciprocal=False, inverse=None):
   
    G["links"][a].append({"to": b, "type": relation})
    if inverse is not None:
        G["links"][b].append({"to": a, "type": inverse})
    elif reciprocal:
        G["links"][b].append({"to": a, "type": relation})
    return G

def show_person(G, name):
    
    p = G["people"].get(name)
    rels = G["links"].get(name, [])
    return {
        "name": name,
        "age": p["age"] if p else None,
        "job": p["job"] if p else None,
        "links": rels
    }

if __name__ == "__main__":
    G = make_group()

    
    add_person(G, "Jill",   age=26, job="biologist")
    add_person(G, "Zalika", age=28, job="artist")
    add_person(G, "John",   age=27, job="writer")
    add_person(G, "Nash",   age=34, job="chef")

    
    connect(G, "Jill",   "friend",  "Zalika", reciprocal=True)
    connect(G, "Jill",   "partner", "John",   reciprocal=True)
    connect(G, "Nash",   "cousin",  "John",   reciprocal=True)
    connect(G, "Nash",   "landlord","Zalika", inverse="tenant")

    print(show_person(G, "Jill"))
    print(show_person(G, "Zalika"))
    print(show_person(G, "John"))
    print(show_person(G, "Nash"))
