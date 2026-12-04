str1 = "listen"
str2 = "silent"

def check_anagram(s1,s2):
    if len(s1) != len(s2):
        return False
    char_count = {}
    
    for char in s1:
        char_count[char] = char_count.get(char,0)+1
    
    for char in s2:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] < 0:
            return False
    return True
print(check_anagram(str1,str2))
