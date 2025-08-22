

arr =[1,10,11,12,13,34,35]

odd_list=[]

even_list=[]

for num in arr:
    if num%2==0:
        even_list.append(num)
    else:
        odd_list.append(num)
print(odd_list,"odd numbers",even_list,"even numbers")