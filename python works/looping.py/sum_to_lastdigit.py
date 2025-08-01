
#set a number
#set a sum
#loop
    #extract a last digit
    #add last digit with sum
    #remove last digit from sum
    #print sum


number = 174

sum =0

while number!=0:
    last_digit = number %10
    sum +=last_digit
    number = number//10

    print(sum)
