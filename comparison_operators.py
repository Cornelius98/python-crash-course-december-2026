# Greater (>)
a = 100
b = 20

if b > a:
    print("Yes is greater")
else:
    print("No is less")

#Greater than or equal (>=)
c = 10
d = 10
if c >= d:
    print("Yes is greater than")
else:
    print("No is less than")

#Less than (<)
e = 30
f = 50
if e < f:
    print("Yes is less than")
else:
    print("No is not less than")

#Less than or equal to (<=)
g = 100
h = 50
if g <= h:
    print("Yes is less than or equal to")
else:
    print("No is not less than or equal to")

#Equality operator (==)
j = 50
k = 60
if j == k:
    print("Yes is equal to")
else:
    print("No is not equal to")

# Not equal to operator (!=, <>, not)
password_registration = "123" #stores in database
password_login = "123" #Input from login form

if password_registration != password_login:
    print("Wrong password, try again")
else:
    print("Welcome to account")