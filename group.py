
"""An example of how to represent a group of acquaintances in Python."""

people = {
    "Jill": {
        "age": 25,
        "job": "Biologist",
        "connections": {
            "Felix": "friend",
            "John": "partner"
        }
    },
    "Felix": {
        "age": 22,
        "job": "Student",
        "connections": {
            "Jill": "friend"
        }
    },
    "John": {
        "age": 27,
        "job": "Writer",
        "connections": {
            "Jill": "partner"
        }
    },
    "Nash": {
        "age": 34,
        "job": "Chef",
        "connections": {
            "John": "cousin",
            "Zalika": "landlord"
        }
    }
}


def ensure_person(network, name, age=None, job=None):
    if name not in network:
        network[name] = {"age": age, "job": job, "connections": {}}
    else:
        if age is not None and network[name].get("age") is None:
            network[name]["age"] = age
        if job is not None and network[name].get("job") is None:
            network[name]["job"] = job
    if "connections" not in network[name]:
        network[name]["connections"] = {}

def add_person(name, age=None, job=None, relations=None, network=people):
    ensure_person(network, name, age, job)
    relations = relations or {}
    for other, rel in relations.items():
        ensure_person(network, other)  
        network[name]["connections"][other] = rel
        
        if name not in network[other]["connections"]:
            network[other]["connections"][name] = rel
    return network[name]

def forget(person1, person2, network=people):
    if person1 in network:
        network[person1].setdefault("connections", {})
        network[person1]["connections"].pop(person2, None)
    if person2 in network:
        network[person2].setdefault("connections", {})
        network[person2]["connections"].pop(person1, None)

def average_age(network=people):
    ages = [
        info.get("age")
        for info in network.values()
        if isinstance(info.get("age"), (int, float))
    ]
    if not ages:
        return None
    return sum(ages) / len(ages)


if __name__ == "__main__":
    # add_person("Frank", 30, "Engineer", {"Jill": "friend"})
    # print("Avg age:", average_age())
    # forget("Jill", "John")


    # --- Stats using comprehensions ---
    # 1) Maximum age among all members
    ages_all = [info.get("age") for info in people.values() if isinstance(info.get("age"), (int, float))]
    max_age_all = max(ages_all) if ages_all else None

    # 2) Average (mean) number of relations per person
    relation_counts = [len(p.get("connections", {})) for p in people.values()]
    avg_relations = (sum(relation_counts) / len(relation_counts)) if relation_counts else None

    # 3) Maximum age among people who have at least one connection
    ages_with_any_relation = [p.get("age") for p in people.values()
                              if isinstance(p.get("age"), (int, float)) and len(p.get("connections", {})) > 0]
    max_age_with_any_relation = max(ages_with_any_relation) if ages_with_any_relation else None

    # 4) Maximum age among people who have at least one "friend" relation
    ages_with_friend = [
        p.get("age")
        for p in people.values()
        if isinstance(p.get("age"), (int, float))
           and any((isinstance(rel, str) and rel.lower() == "friend") for rel in p.get("connections", {}).values())
    ]
    max_age_with_friend = max(ages_with_friend) if ages_with_friend else None

    print(f"Max age (all): {max_age_all if max_age_all is not None else 'N/A'}")
    print(f"Average number of relations: {avg_relations if avg_relations is not None else 'N/A'}")
    print(f"Max age (has ≥1 relation): {max_age_with_any_relation if max_age_with_any_relation is not None else 'N/A'}")
    print(f"Max age (has ≥1 'friend'): {max_age_with_friend if max_age_with_friend is not None else 'N/A'}")
