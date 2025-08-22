#comprehension

#easy way for creating list,set,dictionary from iterable

#syntax

#[expression iteration codition]


arr=[2,4,14,22]

#square_list
#cube_list

sqaure_list =[num**2 for num in arr]

print(sqaure_list)

cube_list=[num**3 for num in arr]

print(cube_list)

even_numbers =[num for num in arr if num%2==0]

print(even_numbers)

odd_numbers=[num for num in arr if num!=0]

print(odd_numbers)

greater_num=[num for num in arr if num>5]

print(greater_num)