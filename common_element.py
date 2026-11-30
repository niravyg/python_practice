list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common_element = []

for element in list1:
    var1 = element
    for element2 in list2:
        var2 = element2
        if var1 == var2:
            common_element.append(var1)
print(f"common elements from both lists are : {common_element}")