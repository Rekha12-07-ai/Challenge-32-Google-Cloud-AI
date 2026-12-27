Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> 
... 
... 
... marks = [78, 45, 92, 56, 38, 81, 67, 74]
... total = sum(marks)
... average = total / len(marks)
... passed = 0
... failed = 0
... 
... for mark in marks:
...     if mark >= 50:
...         passed += 1
...     else:
...         failed += 1
... 
... print("STUDENT PERFORMANCE REPORT")
... print("--------------------------")
... print("Total students:", len(marks))
... print("Total marks:", total)
... print("Average marks:", round(average, 2))
... print("Highest marks:", max(marks))
... print("Lowest marks:", min(marks))
... print("Passed students:", passed)
... print("Failed students:", failed)
... print("Pass percentage:", round(passed / len(marks) * 100, 2))
... 
... if average >= 60:
...     print("Overall performance: Good")
... else:
