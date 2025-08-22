for row in range(1,7):
    for space in range(row-7):
        print("",end="")
    for col in range(7-row):
        print("*",end="")
    print()