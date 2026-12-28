
# Challenge 28 - Day 4
# Conditional Statements and Loops

# Exercise 1: Even or Odd
n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even")
else:
    print("Odd")


# Exercise 2: Positive or Negative
n = int(input("Enter a number: "))

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")


# Exercise 3: Largest of Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("First number is largest")
elif b > a:
    print("Second number is largest")
else:
    print("Both are equal")


# Exercise 4: Multiplication Table
n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# Exercise 5: Sum of First N Numbers
n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Total =", total)
