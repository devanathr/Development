
#-ve              -4    -3   -2     -1
list_expenses = [10000,12000,13000,14000]

#+ve                 0      1       2        3

list_expenses[1] = 12500

#iteration
#indexing

for i in range(0,len(list_expenses)):

    print(list_expenses[i])

    #next methord

#for l in list_expenses:
   # print(l)

total_expense =0

#mthord1

for i in range(0,len(list_expenses)):
    total_expense+=list_expenses[i]

print(total_expense)

#methord2

#for l in list_expenses:
 #   total_expense+=l
#print(total_expense)

costly_exp=max(list_expenses)

print(costly_exp)

avg_expense = total_expense/len(list_expenses)

print(avg_expense)

