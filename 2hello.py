# Function to calculate sum
def find_sum(a, b):
    return a + b

# Function to calculate difference
def find_difference(a, b):
    return a - b

# Function to calculate product
def find_product(a, b):
    return a * b

# Function to calculate quotient
def find_quotient(a, b):
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

# Function to calculate modulus
def find_modulus(a, b):
    if b != 0:
        return a % b
    else:
        return "Cannot find modulus with zero"


# Taking input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Calling functions and printing results
print("Sum:", find_sum(num1, num2))
print("Difference:", find_difference(num1, num2))
print("Product:", find_product(num1, num2))
print("Quotient:", find_quotient(num1, num2))
print("Modulus:", find_modulus(num1, num2))