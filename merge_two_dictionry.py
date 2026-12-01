dict1 = {
    "apple": 10,
    "banana": 20,
    "orange": 30
}

dict2 = {
    "banana": 15,
    "orange": 5,
    "grapes": 25
}

for key,value in dict2.items():
    if key not in dict1:
        dict1[key] = value

print("Merged dictionary:", dict1)