# x=int((input("Enter the num1:")))
# y=int((input("Enter the num2:")))
# z=x+y
# print("The sum of above two numbers is:",z)

#int(): Converts to an integer
#float(): Converts to an floating point
#str(): converts to string
#bool(): converts to boolean
#list(): converts to a list
#tuple(): converts to a tuple
#dict(): converts to a dictionary
#set(): converts to a set

# z=30
# print(type(z))
# float_z=float(z)
# #print(type(float_z))
# print(f"Integer: {z}, Type: {type(z)}")
# print(f"Converted to Float: {float_z}, Type: {type(float_z)}")
# string_z=str(z)
# print(f"Converted to string: {z}, Type:{type(string_z)}")
# complex_z=complex(z)
# print(f"Convrted to complex: {z}, {complex_z}, Type: {type(complex_z)} ")

# # #Implicit Conversion
# num_int = 5
# num_float = 2
# result = num_int + num_float # num_int (5) is implicitly converted to 5.0
# print(result)       # Output: 7.5
# print(type(result)) # Output: <class 'float'>


# a=20
# b=3
# c=a+b
# print(a+b)
# print(c)
# print(type(c))


# #Explicit Conversion
# num_str = "123"
# num_int = int(num_str) # Explicitly converting string to integer
# print(num_int)       # Output: 123
# print(type(num_int)) # Output: <class 'int'>

# age = 25
# age_str = str(age) # Explicitly converting integer to string
# print(f"My age is: {age_str}" ) # Output: My age is: 25

# #Python
# user_input = input("Enter something: ")
# print(f"You entered: '{user_input}', and its type is: {type(user_input)}")

# If you type 123
# Output: You entered: '123', and its type is: <class 'str'>

# a="123"
# int_a=int(a)
# print(f"a is {type(a)}, and int_a is {type(int_a)}")

# # Example 1: String with letters
# try:
#     s_invalid_1 = "abc"
#     i_invalid_1 = int(s_invalid_1)
# except ValueError as e:
#     print(f"Error converting '{s_invalid_1}': {e}")
# # Output: Error converting 'abc': invalid literal for int() with base 10: 'abc'

# Example 2: String with decimal point (for int conversion)
try:
    a = 3.14
    b = int(a)
except ValueError as e:
    print(f"Error converting '{a}': {e}") # Output: Error converting '3.14': invalid literal for int() with base 10: '3.14'
print(type(b))

# Example 3: String with leading/trailing spaces (int() can handle this if only spaces)
# try:
#     s_valid_space = "   123   "
#     i_valid_space = int(s_valid_space)
#     print(f"Converted '{s_valid_space}' to: {i_valid_space}")
# except ValueError as e:
#     print(f"Error converting '{s_valid_space}': {e}")
# # Output: Converted '   123   ' to: 123

