"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

my_group = zenan + zewei + fangping
group = {
    "zenan": {
        "age": 18,
        "job": "无业游民",
        "connections": [
            {"name": "zewei", "relation": "战友"},
            {"name": "fangping", "relation": "战友"}
        ]
    },
    "zewei": {
        "age": 18,
        "job": "无业游民",
        "connections": [
            {"name": "zenan", "relation": "战友"},
            {"name": "fangping", "relation": "战友"}
        ]
    },
    "fangping": {
        "age": 18,
        "job": "无业游民",
        "connections": [
            {"name": "zenan", "relation": "战友"},
            {"name": "zewei", "relation": "战友"}
        ]
    }
}
