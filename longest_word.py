sentence = "Python is an amazing programming language"

# create list of words from the sentence
words = sentence.split()

# find the longest word in the list
longest = ""

# iterate through the list of words
for word in words:
    # check if the current word is longer than the longest word found so far
    if len(word) > len(longest):
        longest = word

print("The longest word is:", longest)