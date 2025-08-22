

length =[1,2,4,5]

#     0 1 2 3 -->index
#     1 2 3 4 -->range
#     i j

for i in range(0,len(length)-1):

    j=i+1

    difference= length[j] - length[i]

    if difference!=1:

        print(length[i]+1,"misssing number")

        