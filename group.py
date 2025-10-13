"""An example of how to represent a group of acquaintances in Python."""


my_group = {
	"Jill": {
		"age": 26,
		"job": "biologist",
		"connections": [
			{"type": "friend", "with": "Zalika"},
			{"type": "partner", "with": "John"},
		],
	},
	"Zalika": {
		"age": 28,
		"job": "artist",
		"connections": [
			{"type": "friend", "with": "Jill"},
		],
	},
	"John": {
		"age": 27,
		"job": "writer",
		"connections": [
			{"type": "partner", "with": "Jill"},
		],
	},
	"Nash": {
		"age": 34,
		"job": "chef",
		"connections": [
			{"type": "cousin", "with": "John"},
			{"type": "landlord", "with": "Zalika"},
		],
	},
}


def pretty_print_person(name: str, person: dict) -> None:
	"""Print a short summary for a single person."""
	job = person.get("job") or "(no job specified)"
	print(f"{name}: {person.get('age')} years old, {job}")
	conns = person.get("connections") or []
	if not conns:
		print("  (no connections)")
		return
	for c in conns:
		# connection entry is expected to be { 'type': <rel>, 'with': <name> }
		print(f"  - {c['type']}: {c['with']}")


def pretty_print_group(group: dict) -> None:
	"""Print all people in the group and their connections."""
	for name, person in group.items():
		pretty_print_person(name, person)
		print()


if __name__ == "__main__":
	# Quick smoke demo
	print("Group summary:\n")
	pretty_print_group(my_group)
