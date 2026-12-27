

# 1. Grade calculation
mark = int(input("Enter a mark (0-100): "))

if mark < 0 or mark > 100:
    print("Invalid mark")
elif mark >= 90:
    print("Grade: A")
elif mark >= 75:
    print("Grade: B")
elif mark >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")

# 2. Even or odd
number = int(input("\nEnter a number: "))

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# 3. Largest of three numbers
a = int(input("\nEnter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)

# 4. Multiplication table
num = int(input("\nEnter a table number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# 5. Sum using a while loop
n = int(input("\nEnter a positive number: "))
total = 0
i = 1

while i <= n:
    total += i
    i += 1

print("Sum from 1 to", n, "is", total)
