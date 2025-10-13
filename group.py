"""An example of how to represent a group of acquaintances in Python."""

# Your code to go here...

group = {
    "Person": {"Jill" : ["26", "Biologist"],
             "Zalika":["28","Artist"],
             "John":["27","Writer"],
             "Nash":["34","Chef"]
             },
    "Relationship": {
        "Zalika":"Jill's friend" , "Jill": "Zalika's friend",
        "John":"Jill's partner", "Jill": "John's partner",
        "John":"Nash's cousin", "Nash":"John's cousin",
        "Zalika":"Nash's Landlord", "Nash":"Zalika's Landlord"
        }
}


print(group["Person"]["Jill"][0])
print(group["Person"]["Jill"][1])
print(group["Relationship"]["Jill"])

print(group["Person"]["Zalika"][0])
print(group["Person"]["Zalika"][1])
print(group["Relationship"]["Zalika"])

print(group["Person"]["John"][0])
print(group["Person"]["John"][1])
print(group["Relationship"]["John"])

print(group["Person"]["Nash"][0])
print(group["Person"]["Nash"][1])
print(group["Relationship"]["Nash"])




# "Jill is 26, a biologist and she is Zalika's friend and John's partner.
# Zalika is 28, an artist, and Jill's friend
# John is 27, a writer, and Jill's partner.
# Nash is 34, a chef, John's cousin and Zalika's landlord."



