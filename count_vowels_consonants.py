# Take input from the user
text = list(input("Enter a  String:"))
print(text)
#vowels list 
predefine_vowels = ['a','e','i','o','u']
#create empty lists of vowels
vowels = []
#create empty lists of consonants
consonants = []
# for count of vowels
vowels_count = 0
# for count of consonants
consonants_count = 0
# check each letter whether it is vowels or not
for letter in text:
    if letter in predefine_vowels:
        vowels.append(letter)
        vowels_count +=1
        
    else:
        consonants.append(letter)
        consonants_count +=1
         
print(f"vowels : {vowels_count}")
print(f"consonants : {consonants_count} {consonants}")