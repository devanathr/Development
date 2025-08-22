text ="the quick brown fox jumped over the lazy dog".casefold()

# program to chech it is panagram

alphabet = "abcdefghijklmnopqrstuvwxyz"

is_alpha = True


for ch in alphabet:
    if ch not in text:

        is_alpha = False

        break

print(is_alpha)


  
