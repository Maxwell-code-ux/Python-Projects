"PIG_LATIN" 
sentence= str(input()) #takes an input and stores as a string 
words = sentence.split()
pig_latin = []
for word in words: # take everything after the first letter + first letter + "ay"
    phrase = (word[1: ] + word[0] +     "ay") #this forms the pig latin
    pig_latin.append(phrase)
print(" ".join(pig_latin))