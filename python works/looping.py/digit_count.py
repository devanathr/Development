


#set number
#set count 0
    #loop
    #last digit
    #increment last digit
    #remove last digit
#display count

number = 34567

count = 0

while(number!=0):
    digit=number%10
    count+=1
    number=number//10

print(count)
