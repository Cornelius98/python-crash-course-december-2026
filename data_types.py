#Integer - whole number
customer_age = 10
print("Integer: ", customer_age)

#Float - decimal number or fraction
pie = 3.142
print("Float: ", pie)

#Character - single entity enclosed in quotes
my_char = "A"
print("Character: ", my_char)

#String - group of characters enclosed in quotes, single or double quotes
python_founder = "Guido Van Rossum"
print("String: ", python_founder)

#List (Array) - comma separated values inside square brackets
fruits_list = ['apple', 'banana', 'orange', 'guava']
fruits_list.append("mango")
print("List: ", fruits_list)

#Tuple - keeps ordered, immutable items
tuple_grades = (70, 80, 60, 50, 85)
print("Tuple: ", tuple_grades)

#Set - keeps unique values, no duplicates, unordered
my_set = {10, 20, 50, 60, 20}
print("Set: ", my_set)

#Dictionary - keeps key-value pair notation
person = {
    "fname": "Guido",
    "mname": "Van",
    "lname": "Rossum",
    "organization": "Wiskunde Informatica",
    "country": "Netherlands"
}
print("Dictionary: ", person)
print(person["fname"])

#Boolean - means a True or False
is_true = True
is_false = False
print("Boolean: ", is_true, "\nBoolean: ", is_false)

#None - represents a null or empty
x = None
print("None: ", x)

#Bytes
data = b"Hellow Word"
print("Bytes: ", data)
print("H: ", data[0])

data_array = bytearray(b"Hello World")
print("Byte Array: ", data_array)
print("Byte Array H: ", data_array[0])
print("Byte Array e: ", data_array[1])

#Memoryview
customer_1 = bytearray([10, 50, 60, 70])
customer_2 = memoryview(customer_1)
print("Memoryview Byte: ", customer_2[0])

mem_1 = b"5"
mem_2 = memoryview(mem_1)
print("Byte Array: ", mem_2[0])
