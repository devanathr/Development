age = int(input("Enter age "))

if age<0:
    print("invalid input")

elif age<13:
    print("child")

elif age<20:
    print("teen")
elif age<60:
    print("adult")
elif age>60:
    print("senior")

else:
    print("invalid")   