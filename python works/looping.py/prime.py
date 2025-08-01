
num=int(input("enter number"))

is_prime=True

for i in range(num%2==0):

    is_prime=False
    break

result ="prime number "if is_prime==True else is_prime==False

print(result)



