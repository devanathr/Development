
# bill amount --> read bill amount

# dines counnt --> read dines count 

#calculate tip amount as 12% of bill amount 

# add 8% of gst along with bill amount

# calculate total amount and bill split



bill_amount = int(input("Enter the bill amount"))

dines_count =int( input("Enter the number of dines "))

TIP_AMOUNT =( 12/100)* bill_amount


GST = (8/100)* bill_amount


total_amount = bill_amount + TIP_AMOUNT + GST


bill_split = total_amount/dines_count


print(total_amount)


print(bill_split)


