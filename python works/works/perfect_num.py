

for num in range(1, 1001):
    divisors_sum = 0
    
    for i in range(1, num):
        if num % i == 0:
            divisors_sum += i
    
    
    if divisors_sum == num:
        print(num)

