
name = input("Enter student name: ")
age = int(input("Enter age: "))
department = input("Enter department: ")

python_mark = float(input("Enter Python mark: "))
logic_mark = float(input("Enter logic mark: "))
data_mark = float(input("Enter data literacy mark: "))

total = python_mark + logic_mark + data_mark
average = total / 3

print("\nSTUDENT PROFILE")
print("------------------------")
print("Name:", name)
print("Age:", age)
print("Department:", department)
print("Python:", python_mark)
print("Logic:", logic_mark)
print("Data literacy:", data_mark)
print("Total:", total)
print("Average:", round(average, 2))

print("\nData type verification")
print("Name:", type(name))
print("Age:", type(age))
print("Average:", type(average))
