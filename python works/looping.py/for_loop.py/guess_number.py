from random import randint

target = randint(1,10)


attempt = 0


while True:
    number=int(input("guess the number"))

    attempt+=1

    if number==target:

        print(attempt,"attempt times")

        print("congrats")

        break
       
