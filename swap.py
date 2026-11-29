
a = float(input("Enter first account balance: "))
b = float(input("Enter second account balance: "))

print("Before swapping:")
print("Account 1:", a)
print("Account 2:", b)

temp = a
a = b
b = temp

print("After swapping:")
print("Account 1:", a)
print("Account 2:", b)
