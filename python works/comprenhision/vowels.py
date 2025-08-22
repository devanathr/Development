words=["apple","banana","carrot","drumstick","egg","orange"]

#create a new list of words starting with vowels

vowels_word=[w for w in words if w[0].lower()in "aeiou"]

print(vowels_word)

#print longest word

longest_word =max(words,key=len)

print(longest_word)

shortest_word=min(words,key=len)

print(shortest_word)

word_dictionary={w:len(w) for w in words}

print(word_dictionary)