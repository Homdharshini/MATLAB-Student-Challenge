# MATLAB Challenge - Week 1 Baseline

print("Hello MATLAB Challenge!")

name = "Student"
year = 2

print(name)
print(year)

a = 20
b = 30

print(a + b)
print(a * b)

age = 20

if age >= 18:
    print("Eligible")
else:
    print("Not eligible")
# Five Conditional and Loop Exercises

# 1. Check even or odd
num = 10
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 2. Find the largest of two numbers
a = 15
b = 20
if a > b:
    print("Largest:", a)
else:
    print("Largest:", b)

# 3. Print numbers from 1 to 10
for i in range(1, 11):
    print(i)

# 4. Sum of numbers from 1 to 5
total = 0
for i in range(1, 6):
    total += i
print("Sum:", total)

# 5. Multiplication table
num = 5
for i in range(1, 6):
    print(num, "x", i, "=", num * i)
