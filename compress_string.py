text = "aaabbccccdd"



def compress_string(text):
    
    # Final string
    result = ""
    #count the occurrences of each character
    count = 1
    
    # access each character in the string
    for i in range(1,len(text)):
        # if the current character is the same as the previous one, increment the count
        if text[i] == text[i-1]:
            count += 1
        else:
            # append the character and its count to the result string
            result += text[i-1] + str(count)
            count = 1
    
    # append the last character and its count to the result string
    result += text[-1] + str(count)
    
    return result
print(compress_string(text))