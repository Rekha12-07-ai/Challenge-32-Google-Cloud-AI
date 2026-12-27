
import csv

students = []
count = int(input("Enter number of students: "))

if count <= 0:
    print("Please enter a positive student count.")
    raise SystemExit

for i in range(count):
    print("\nStudent", i + 1)
    name = input("Enter name: ")
    mark = float(input("Enter mark (0-100): "))

    while not 0 <= mark <= 100:
        mark = float(input("Invalid. Enter mark (0-100): "))

    if mark >= 50:
        status = "Pass"
    else:
        status = "Fail"

    students.append([name, mark, status])

with open("baseline_results.csv", "w",
          newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Student", "Mark", "Status"])
    writer.writerows(students)

marks = [student[1] for student in students]
passed = sum(1 for student in students if student[2] == "Pass")

print("\nCLASS SUMMARY")
print("------------------------")
print("Total students:", count)
print("Average:", round(sum(marks) / count, 2))
print("Highest:", max(marks))
print("Lowest:", min(marks))
print("Passed:", passed)
print("Failed:", count - passed)
print("Pass percentage:", round(passed / count * 100, 2), "%")
print("Results saved to baseline_results.csv")
