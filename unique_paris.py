numbers = [1, 5, 7, -1, 5]
target = 6

unique_pairs = []

for i in range(len(numbers)):
    for j in range(i+1,len(numbers)):
        if numbers[i] + numbers[j] == target:
            pair = (numbers[i],numbers[j])
            if pair not in unique_pairs and (pair[1], pair[0]) not in unique_pairs:
                unique_pairs.append(pair)

print(unique_pairs)