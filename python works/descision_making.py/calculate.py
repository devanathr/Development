

mark1 = int(input("Enter mark1:"))
mark2 = int(input("Enter mark2:"))
mark3  = int(input("Enter mark3:"))

total = mark1 + mark2 + mark3

if total>140:

    print("good")

elif total>120 and total<=140:
    print("avg")

elif total<120:
    print("bad")


