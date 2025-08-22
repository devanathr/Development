text = input("enter word").casefold()

vowels = "aeiou"

v_count = 0

c_count = 0

for ch in text:
    if ch in vowels:
        v_count+=1
    elif ch.isalpha():
        c_count+=1

print("vowel count",v_count)

print("constant count",c_count)

       