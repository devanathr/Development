#lamda function

#short one line fnction without name

#syuntax

#lamda p1,p2...pn:expression


square=lambda n:n**2

print(square(3))

add=lambda n1,n2:n1+n2

print(add(200,300))

last_digit_max=lambda n1,n2:n1 if n1%10 > n2%10 else n2

print(last_digit_max(123,175))