words = ["apple", "ant", "banana", "ball", "cat"]

grouped_words = {}

for word in  words:
    first_char = word[0]
    if first_char not in grouped_words:
        grouped_words[first_char] = []
    grouped_words[first_char].append(word)
    
print(grouped_words)