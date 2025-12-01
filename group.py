def average_age(group):
    """Compute the average age of the group's members.

    Parameters
    ----------
    group : dict
        Mapping from person names to person info dictionaries.

    Returns
    -------
    float
        Average age of all people in the group.
    """
    # Collect all ages from the group's members, then compute arithmetic mean.
    all_ages = [person["age"] for person in group.values()]
    return sum(all_ages) / len(group)


def forget(group, person1, person2):
    """Remove the connection between two people inside the given group.

    This updates the 'relations' entry for both people, if present.

    Parameters
    ----------
    group : dict
        The friend group dictionary to operate on.
    person1 : str
        Name of the first person.
    person2 : str
        Name of the second person.
    """
    # Use .pop(key, None) so it's safe even if the relation doesn't exist.
    group[person1]["relations"].pop(person2, None)
    group[person2]["relations"].pop(person1, None)


def add_person(group, name, age, job, relations):
    """Add a new person with the given characteristics to the group.

    Parameters
    ----------
    group : dict
        The friend group dictionary to modify.
    name : str
        Name of the new person.
    age : int
        Age of the new person.
    job : str
        Job of the new person.
    relations : dict
        Mapping from other people's names to relation descriptions.
    """
    # Construct the person record and insert it into the group mapping.
    new_person = {
        "age": age,
        "job": job,
        "relations": relations,
    }
    group[name] = new_person


if __name__ == "__main__":
    
    group = {
        "Jill": {
            "age": 26,
            "job": "biologist",
            "relations": {
                "Zalika": "friend",
                "John": "partner",
            },
        },
        "Zalika": {
            "age": 28,
            "job": "artist",
            "relations": {
                "Jill": "friend",
            },
        },
        "John": {
            "age": 27,
            "job": "writer",
            "relations": {
                "Jill": "partner",
            },
        },
    }

    # Relations of Nash to other people in the group
    nash_relations = {
        "John": "cousin",
        "Zalika": "landlord",
    }

    # Mutate the local group object using our refactored functions.
    add_person(group, "Nash", 34, "chef", nash_relations)
    forget(group, "Nash", "John")

    assert len(group) == 4, "Group should have 4 members"
    assert average_age(group) == 28.75, "Average age of the group is incorrect!"
    assert len(group["Nash"]["relations"]) == 1, "Nash should only have one relation"
    print("All assertions have passed!")
