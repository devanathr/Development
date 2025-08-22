def max_odd_number(num):

    while(num!=0):
        digit = num%10

        if digit%2!=0:
            print(num)

            break
        num = num//10

max_odd_number(123456)
