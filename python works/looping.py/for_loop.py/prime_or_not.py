
number = int(input("enter number"))
is_prime = True

for i in range(2,number):

    if number%2==0:

        is_prime = False

        break

result = "prime number " if is_prime==True else "not prime number"

print(result)
