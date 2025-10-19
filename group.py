"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...


group = {
    "zenan": {
        "age": 21,
        "job": "无业游民",
        "connections": [
            {"name": "zewei", "relation": "战友"},
            {"name": "fangping", "relation": "战友"},
        ],
    },
    "zewei": {
        "age": 22,
        "job": "无业游民",
        "connections": [
            {"name": "zenan", "relation": "战友"},
            {"name": "fangping", "relation": "战友"},
        ],
    },
    "fangping": {
        "age": 20,
        "job": "无业游民",
        "connections": [
            {"name": "zenan", "relation": "战友"},
            {"name": "zewei", "relation": "战友"},
        ],
    },
}


max_age_all = max(p["age"] for p in group.values())


relation_counts = [len(p["connections"]) for p in group.values()]
avg_relations = (sum(relation_counts) / len(relation_counts)) if relation_counts else 0.0


ages_with_any_relation = [p["age"] for p in group.values() if p["connections"]]
max_age_with_any_relation = max(ages_with_any_relation) if ages_with_any_relation else None


FRIEND_LABELS = {"friend", "朋友", "战友"}
ages_with_friend = [
    p["age"]
    for p in group.values()
    if any(c["relation"] in FRIEND_LABELS for c in p["connections"])
]
max_age_with_friend = max(ages_with_friend) if ages_with_friend else None


print(f"Maximum age (all): {max_age_all}")
print(f"Average number of relations per person: {avg_relations:.2f}")
print(f"Maximum age (has ≥1 relation): {max_age_with_any_relation}")
print(f"Maximum age (has ≥1 friend): {max_age_with_friend}")


for name, info in group.items():
    print(f"{name} ({info['age']} yrs, {info['job']}):")
    for c in info["connections"]:
        print(f"  - {c['relation']}: {c['name']}")
    print()
