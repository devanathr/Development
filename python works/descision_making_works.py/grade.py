mark1 = int(input("enter mark1"))
mark2 = int(input("enter mark2"))
mark3 = int(input("enter mark3"))
mark4 = int(input("enter mark4"))
mark5 = int(input("enter mark5"))

average =mark1+mark2+mark3+mark4+mark5

if average<=40:
    print("fail")

elif average<=51:
    print("D")

elif average<=70:
    print("C")

elif average<=85:
    print("B")

elif average<=100:
    print("A")

else:
    print("invalid input")
