# reprent type of data value that a that a varibale can hold

#--> this is a line command 

# int float string boolean

number = 123              #int

print(type(number))

rating = 5.0              #float

print(type(rating))

name = "Devanath"        #string

print(type(name))

is_open = True            #boolean

print(type(is_open))



#bill total
#no of dines
#tip amount
#calculate individual split

bill_total = int( input("enter bill amount:"))

dines = int  (input("enter no of dines:"))

tip_amount = int ( input("enter the tip amount:"))


total_amount = bill_total + tip_amount

individual_split = total_amount / dines

print(individual_split)