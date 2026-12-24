a = 50
b = 100

#Checking if b >= a, using long hand if statement
if b >= a:
    print("Long Hand: b is greater than a")
else:
    print("Long Hand: b is less than a")

#Checking if b >= a, using short hand if statement (ternary operator)
result = "Short Hand: b is greater than a" if b >= a else "short Hand: b is less than a"
print(result)

print("Short Hand: b is greater than a") if b >= a else (
print("short Hand: b is less than a"))
