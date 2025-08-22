#given a num find the closest to zero

arr=[-2,-3,-4,-1,1,2,4,3]

closest_num = arr[0]

for num in arr:
    
    if abs(num)<abs(closest_num):

        closest_num = num

if closest_num<0 and abs(closest_num) in arr:

    closest_num = abs(closest_num)


print(closest_num)

