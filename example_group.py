"""
example_group.py

This file contains an example data structure representing a small group of
people and their connections. It implements:
- A dictionary-of-dictionaries model for people keyed by a unique id (name here)
- Optional job field (None when absent)
- Connections stored as a list of (other_person_id, relation) tuples

It also includes helper functions to:
- Pretty-print the group
- Check whether connections are reciprocal for a given relation type

Run the file as a script to see the example and reciprocity checks.
"""

from typing import Dict, List, Tuple, Optional

PersonID = str
Relation = str

# Model: people: Dict[PersonID, Dict]
# Each person dict contains: name, age, job (optional), connections: List[Tuple[PersonID, Relation]]

people: Dict[PersonID, Dict] = {
    "Jill": {
        "name": "Jill",
        "age": 26,
        "job": "biologist",
        # Jill is Zalika's friend and John's partner
        "connections": [("Zalika", "friend"), ("John", "partner")],
    },
    "Zalika": {
        "name": "Zalika",
        "age": 28,
        "job": "artist",
        # Zalika is Jill's friend
        "connections": [("Jill", "friend")],
    },
    "John": {
        "name": "John",
        "age": 27,
        "job": "writer",
        # John is Jill's partner
        "connections": [("Jill", "partner")],
    },
    "Nash": {
        "name": "Nash",
        "age": 34,
        "job": "chef",
        # Nash is John's cousin and Zalika's landlord
        "connections": [("John", "cousin"), ("Zalika", "landlord")],
    },
}


def pretty_print_group(group: Dict[PersonID, Dict]) -> None:
    """Prints each person with their basic info and connections."""
    for pid, info in group.items():
        job = info.get("job") or "(no job)"
        print(f"{info['name']} (age {info['age']}), job: {job}")
        conns = info.get("connections", [])
        if not conns:
            print("  No connections listed.")
        else:
            for other, rel in conns:
                print(f"  - {rel} of {other}")
        print()


def is_connection_reciprocal(group: Dict[PersonID, Dict], a: PersonID, b: PersonID, relation: Relation) -> bool:
    """Checks if 'a' lists 'b' with 'relation' and 'b' lists 'a' with the same relation.

    Note: this function tests exact relation match. In real data, reciprocal
    relations may use different verbs ("landlord" vs "tenant"), so consider
    a mapping if you want semantic reciprocity.
    """
    a_conns = group.get(a, {}).get("connections", [])
    b_conns = group.get(b, {}).get("connections", [])

    a_lists_b = any(other == b and rel == relation for other, rel in a_conns)
    b_lists_a = any(other == a and rel == relation for other, rel in b_conns)
    return a_lists_b and b_lists_a


def find_nonreciprocal(group: Dict[PersonID, Dict]) -> List[Tuple[PersonID, PersonID, Relation]]:
    """Return a list of (a, b, relation) where a lists b with relation but b
    does not list a with the same relation."""
    nonreciprocal = []
    for a, info in group.items():
        for b, rel in info.get("connections", []):
            if not is_connection_reciprocal(group, a, b, rel):
                nonreciprocal.append((a, b, rel))
    return nonreciprocal


def forget(group: Dict[PersonID, Dict], a: PersonID, b: PersonID) -> bool:
    """Remove any connections between `a` and `b` in `group`.

    This removes tuples where the other party equals the target (e.g.
    removes all (b, relation) entries from a's connections and all
    (a, relation) entries from b's connections).

    Returns True if any connection was removed, False otherwise.
    """
    removed = False
    if a not in group or b not in group:
        return False

    # Remove entries in a's connections that point to b
    a_conns = group.get(a, {}).get("connections", [])
    new_a_conns = [(other, rel) for (other, rel) in a_conns if other != b]
    if len(new_a_conns) != len(a_conns):
        group[a]["connections"] = new_a_conns
        removed = True

    # Remove entries in b's connections that point to a
    b_conns = group.get(b, {}).get("connections", [])
    new_b_conns = [(other, rel) for (other, rel) in b_conns if other != a]
    if len(new_b_conns) != len(b_conns):
        group[b]["connections"] = new_b_conns
        removed = True

    return removed


def forget_people(a: PersonID, b: PersonID) -> bool:
    """Convenience wrapper to operate on the example `people` mapping."""
    return forget(people, a, b)

def add_person(group: Dict[PersonID, Dict], pid: PersonID, name: str, age: int, job: Optional[str] = None) -> bool:
    """Add a new person to the given group. Returns True if added, False if pid already exists.

    Backwards-compatible helper that operates on an explicit group mapping.
    """
    if pid in group:
        return False
    group[pid] = {
        "name": name,
        "age": age,
        "connections": []
    }
    if job is not None:
        group[pid]["job"] = job
    return True


def add_person_to_group(name: PersonID, age: int, job: Optional[str] = None, relations: Optional[List[Tuple[PersonID, Relation]]] = None, *, reciprocal: bool = True) -> bool:
    """Add a new person to the global `people` mapping.

    Parameters
    - name: unique id for the person (used as key in `people`)
    - age: integer age
    - job: optional job string
    - relations: optional list of (other_person_id, relation) tuples to add as
      connections from the new person to existing people.
    - reciprocal: if True, when the other person exists in `people`, add a
      reciprocal connection from that person back to the new person using the
      same relation string.

    Returns True if the person was added, False if the id already exists.
    """
    pid = name
    if pid in people:
        return False

    # Add base person
    people[pid] = {
        "name": name,
        "age": age,
        "connections": []
    }
    if job is not None:
        people[pid]["job"] = job

    # Add relations if provided
    if relations:
        for other, rel in relations:
            # Add the forward connection
            people[pid]["connections"].append((other, rel))

            # Optionally add reciprocal connection if the other person exists
            if reciprocal and other in people:
                other_conns = people[other].get("connections", [])
                # Only add if an identical tuple doesn't already exist
                if not any(o == pid and r == rel for o, r in other_conns):
                    other_conns.append((pid, rel))
                    people[other]["connections"] = other_conns

    return True


if __name__ == "__main__":
    print("Example group:\n")
    pretty_print_group(people)

    print("Reciprocity checks:\n")
    nonrecips = find_nonreciprocal(people)
    if not nonrecips:
        print("All listed connections are reciprocal (with exact same relation string).")
    else:
        print("Non-reciprocal connections found (a lists b with relation but b does not list a with same relation):")
        for a, b, rel in nonrecips:
            print(f" - {a} -> {b} : {rel}")

    # Demonstrate some queries
    print("\nQuick queries:\n")
    print("Is Jill a friend of Zalika (reciprocal)?", is_connection_reciprocal(people, "Jill", "Zalika", "friend"))
    print("Is John partner with Jill (reciprocal)?", is_connection_reciprocal(people, "John", "Jill", "partner"))
    print("Is Nash landlord of Zalika (reciprocal)?", is_connection_reciprocal(people, "Nash", "Zalika", "landlord"))
    
    print(forget_people("Jill", "John"), "connections removed between Jill and John.")
    print("\nGroup after forgetting Jill and John:\n")
    pretty_print_group(people)  