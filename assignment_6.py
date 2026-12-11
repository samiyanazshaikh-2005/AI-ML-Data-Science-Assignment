# # Q1. Reverse a number without converting it into a string
# num = int(input("Enter a number: "))
# rev = 0
# while num > 0:
#     digit = num % 10
#     rev = rev * 10 + digit
#     num //= 10
# print("Reversed number:", rev)


# # Q2. Check whether a number is palindrome
# num = int(input("Enter a number: "))
# temp = num
# rev = 0
# while num > 0:
#     digit = num % 10
#     rev = rev * 10 + digit
#     num //= 10
# if temp == rev:
#     print("Palindrome")
# else:
#     print("Not Palindrome")


# # Q3. Check whether a number is Armstrong number
# num = int(input("Enter a number: "))
# temp = num
# power = len(str(num))
# total = 0
# while num > 0:
#     digit = num % 10
#     total += digit ** power
#     num //= 10
# if temp == total:
#     print("Armstrong Number")
# else:
#     print("Not Armstrong Number")


# # Q4. Find factorial using loop
# num = int(input("Enter a number: "))
# fact = 1
# for i in range(1, num + 1):
#     fact *= i
# print("Factorial:", fact)


# # Q5. Generate Fibonacci series up to N terms
# n = int(input("Enter number of terms: "))
# a, b = 0, 1
# for i in range(n):
#     print(a, end=" ")
#     a, b = b, a + b
# print()


# # Q6. Check whether a number is prime
# num = int(input("Enter a number: "))
# if num <= 1:
#     print("Not Prime")
# else:
#     for i in range(2, num):
#         if num % i == 0:
#             print("Not Prime")
#             break
#     else:
#         print("Prime Number")


# # Q7. Print all prime numbers between 1 and 100
# for num in range(2, 101):
#     for i in range(2, num):
#         if num % i == 0:
#             break
#     else:
#         print(num, end=" ")
# print()


# # Q8. Find GCD and LCM of two numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# x, y = a, b
# while b != 0:
#     a, b = b, a % b
# gcd = a
# lcm = abs(x * y) // gcd if gcd != 0 else 0
# print("GCD:", gcd)
# print("LCM:", lcm)


# # Q9. Reverse a string without using slicing
# s = input("Enter a string: ")
# rev = ""
# for ch in s:
#     rev = ch + rev
# print("Reversed string:", rev)


# # Q10. Check whether a string is palindrome
# s = input("Enter a string: ")
# rev = ""
# for ch in s:
#     rev = ch + rev
# if s == rev:
#     print("Palindrome")
# else:
#     print("Not Palindrome")


# # Q11. Count vowels, consonants, digits and special characters
# s = input("Enter a string: ")
# vowels = consonants = digits = special = 0
# for ch in s:
#     if ch.isalpha():
#         if ch.lower() in "aeiou":
#             vowels += 1
#         else:
#             consonants += 1
#     elif ch.isdigit():
#         digits += 1
#     elif not ch.isspace():
#         special += 1
# print("Vowels:", vowels)
# print("Consonants:", consonants)
# print("Digits:", digits)
# print("Special Characters:", special)


# # Q12. Find frequency of each character in a string
# s = input("Enter a string: ")
# freq = {}
# for ch in s:
#     freq[ch] = freq.get(ch, 0) + 1
# print("Character Frequency:", freq)


# # Q13. Find first non-repeating character in a string
# s = input("Enter a string: ")
# for ch in s:
#     if s.count(ch) == 1:
#         print("First non-repeating character:", ch)
#         break
# else:
#     print("No non-repeating character found")


# # Q14. Remove duplicate characters from a string
# s = input("Enter a string: ")
# result = ""
# for ch in s:
#     if ch not in result:
#         result += ch
# print("String after removing duplicates:", result)


# # Q15. Check whether two strings are anagrams
# s1 = input("Enter first string: ")
# s2 = input("Enter second string: ")
# if sorted(s1.replace(" ", "").lower()) == sorted(s2.replace(" ", "").lower()):
#     print("Anagrams")
# else:
#     print("Not Anagrams")


# # Q16. Find the longest word in a sentence
# sentence = input("Enter a sentence: ")
# words = sentence.split()
# longest = ""
# for word in words:
#     if len(word) > len(longest):
#         longest = word
# print("Longest word:", longest)


# # Q17. Find second-largest element without sort()
# lst = [10, 20, 5, 40, 30]
# largest = second = float('-inf')
# for num in lst:
#     if num > largest:
#         second = largest
#         largest = num
#     elif largest > num > second:
#         second = num
# if second == float('-inf'):
#     print("Second largest does not exist")
# else:
#     print("Second largest:", second)


# # Q18. Remove duplicate elements from a list without set()
# lst = [1, 2, 3, 2, 4, 1, 5]
# result = []
# for num in lst:
#     if num not in result:
#         result.append(num)
# print("List without duplicates:", result)


# # Q19. Find common elements between two lists
# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
# common = []
# for num in list1:
#     if num in list2 and num not in common:
#         common.append(num)
# print("Common elements:", common)


# # Q20. Move all zeros to the end without changing order
# lst = [0, 1, 0, 3, 12]
# result = []
# for num in lst:
#     if num != 0:
#         result.append(num)
# zeros = len(lst) - len(result)
# result.extend([0] * zeros)
# print("Updated list:", result)


# # Q21. Find missing number from 1 to N
# lst = [1, 2, 3, 5, 6]
# n = 6
# expected = n * (n + 1) // 2
# actual = sum(lst)
# missing = expected - actual
# print("Missing number:", missing)


# # Q22. Find maximum difference where larger element appears later
# lst = [2, 3, 10, 6, 4, 8, 1]
# min_value = lst[0]
# max_diff = float('-inf')
# for i in range(1, len(lst)):
#     difference = lst[i] - min_value
#     if difference > max_diff:
#         max_diff = difference
#     if lst[i] < min_value:
#         min_value = lst[i]
# print("Maximum difference:", max_diff)


# # Q23. Rotate a list to the right by K positions
# lst = [1, 2, 3, 4, 5]
# k = 2
# k = k % len(lst)
# result = lst[-k:] + lst[:-k]
# print("Rotated list:", result)


# # Q24. Find all pairs whose sum equals target
# lst = [2, 4, 3, 5, 7, 8, 1]
# target = 9
# for i in range(len(lst)):
#     for j in range(i + 1, len(lst)):
#         if lst[i] + lst[j] == target:
#             print(lst[i], lst[j])


# # Q25. Count frequency of each word in a paragraph
# paragraph = input("Enter a paragraph: ").lower()
# words = paragraph.split()
# freq = {}
# for word in words:
#     word = word.strip(".,!?;:")
#     if word:
#         freq[word] = freq.get(word, 0) + 1
# print("Word Frequency:", freq)


# # Q26. Merge two dictionaries and add common key values
# dict1 = {'a': 10, 'b': 20, 'c': 30}
# dict2 = {'b': 5, 'c': 10, 'd': 40}
# result = dict1.copy()
# for key, value in dict2.items():
#     result[key] = result.get(key, 0) + value
# print("Merged Dictionary:", result)


# # Q27. Sort dictionary based on values
# data = {'a': 40, 'b': 10, 'c': 30, 'd': 20}
# result = dict(sorted(data.items(), key=lambda x: x[1]))
# print("Sorted Dictionary:", result)


# # Q28. Find student with highest marks
# students = [
#     {'name': 'Amit', 'marks': 85},
#     {'name': 'Rahul', 'marks': 92},
#     {'name': 'Priya', 'marks': 88}
# ]
# highest = students[0]
# for student in students:
#     if student['marks'] > highest['marks']:
#         highest = student
# print("Top Student:", highest['name'])
# print("Highest Marks:", highest['marks'])


# # Q29. Group words based on their first character
# words = ["apple", "ant", "banana", "ball", "cat", "car"]
# groups = {}
# for word in words:
#     first = word[0]
#     if first not in groups:
#         groups[first] = []
#     groups[first].append(word)
# print("Grouped Words:", groups)


# # Q30. Convert two lists into a dictionary
# keys = ['name', 'age', 'city']
# values = ['Amit', 21, 'Pune']
# result = {}
# for i in range(len(keys)):
#     result[keys[i]] = values[i]
# print("Dictionary:", result)


# # Q31. Recursive function to calculate factorial
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1)

# num = int(input("Enter a number: "))
# print("Factorial:", factorial(num))


# # Q32. Recursive function to find sum of digits
# def sum_digits(n):
#     if n == 0:
#         return 0
#     return n % 10 + sum_digits(n // 10)

# num = int(input("Enter a number: "))
# print("Sum of digits:", sum_digits(num))


# # Q33. Implement own map() function without built-in map()
# def my_map(func, lst):
#     result = []
#     for item in lst:
#         result.append(func(item))
#     return result

# def square(n):
#     return n * n

# numbers = [1, 2, 3, 4, 5]
# print(my_map(square, numbers))


# # Q34. Return a new list containing only even numbers
# def even_numbers(lst):
#     result = []
#     for num in lst:
#         if num % 2 == 0:
#             result.append(num)
#     return result

# numbers = [1, 2, 3, 4, 5, 6]
# print(even_numbers(numbers))


# # Q35. Flatten a nested list
# def flatten(lst):
#     result = []
#     for item in lst:
#         if isinstance(item, list):
#             result.extend(flatten(item))
#         else:
#             result.append(item)
#     return result

# numbers = [1, [2, 3], [4, [5, 6]]]
# print(flatten(numbers))


# # Q36. Student Management System
# students = {}

# while True:
#     print("\n1.Add 2.Display 3.Search 4.Update 5.Delete 6.Exit")
#     choice = input("Enter choice: ")

#     if choice == '1':
#         sid = input("Enter student ID: ")
#         name = input("Enter name: ")
#         marks = float(input("Enter marks: "))
#         students[sid] = {"name": name, "marks": marks}
#         print("Student added")

#     elif choice == '2':
#         for sid, details in students.items():
#             print(sid, details)

#     elif choice == '3':
#         sid = input("Enter student ID: ")
#         if sid in students:
#             print(students[sid])
#         else:
#             print("Student not found")

#     elif choice == '4':
#         sid = input("Enter student ID: ")
#         if sid in students:
#             students[sid]["name"] = input("Enter new name: ")
#             students[sid]["marks"] = float(input("Enter new marks: "))
#             print("Student updated")
#         else:
#             print("Student not found")

#     elif choice == '5':
#         sid = input("Enter student ID: ")
#         if sid in students:
#             del students[sid]
#             print("Student deleted")
#         else:
#             print("Student not found")

#     elif choice == '6':
#         break

#     else:
#         print("Invalid choice")


# # Q37. Bank Account Management
# account = {}

# while True:
#     print("\n1.Create 2.Deposit 3.Withdraw 4.Balance 5.Details 6.Exit")
#     choice = input("Enter choice: ")

#     if choice == '1':
#         account["name"] = input("Enter name: ")
#         account["number"] = input("Enter account number: ")
#         account["balance"] = 0
#         print("Account created")

#     elif choice == '2':
#         if account:
#             amount = float(input("Enter deposit amount: "))
#             if amount > 0:
#                 account["balance"] += amount
#                 print("Amount deposited")
#             else:
#                 print("Invalid amount")
#         else:
#             print("Create account first")

#     elif choice == '3':
#         if account:
#             amount = float(input("Enter withdrawal amount: "))
#             if 0 < amount <= account["balance"]:
#                 account["balance"] -= amount
#                 print("Withdrawal successful")
#             else:
#                 print("Invalid amount or insufficient balance")
#         else:
#             print("Create account first")

#     elif choice == '4':
#         if account:
#             print("Balance:", account["balance"])
#         else:
#             print("Create account first")

#     elif choice == '5':
#         if account:
#             print(account)
#         else:
#             print("Create account first")

#     elif choice == '6':
#         break

#     else:
#         print("Invalid choice")


# # Q38. Employee Salary Management
# name = input("Enter employee name: ")
# basic = float(input("Enter basic salary: "))

# hra = basic * 0.20
# da = basic * 0.10
# pf = basic * 0.12

# gross = basic + hra + da
# deductions = pf
# net = gross - deductions

# print("Employee Name:", name)
# print("Basic Salary:", basic)
# print("HRA:", hra)
# print("DA:", da)
# print("Gross Salary:", gross)
# print("Deductions:", deductions)
# print("Net Salary:", net)


# # Q39. Library Management System
# books = {}

# while True:
#     print("\n1.Add Book 2.Display 3.Issue 4.Return 5.Search 6.Exit")
#     choice = input("Enter choice: ")

#     if choice == '1':
#         book_id = input("Enter book ID: ")
#         title = input("Enter book title: ")
#         books[book_id] = {"title": title, "available": True}
#         print("Book added")

#     elif choice == '2':
#         for bid, book in books.items():
#             if book["available"]:
#                 print(bid, book["title"])

#     elif choice == '3':
#         bid = input("Enter book ID: ")
#         if bid in books and books[bid]["available"]:
#             books[bid]["available"] = False
#             print("Book issued")
#         else:
#             print("Book not available")

#     elif choice == '4':
#         bid = input("Enter book ID: ")
#         if bid in books and not books[bid]["available"]:
#             books[bid]["available"] = True
#             print("Book returned")
#         else:
#             print("Invalid book ID or book not issued")

#     elif choice == '5':
#         title = input("Enter book title: ").lower()
#         found = False
#         for bid, book in books.items():
#             if title in book["title"].lower():
#                 print(bid, book)
#                 found = True
#         if not found:
#             print("Book not found")

#     elif choice == '6':
#         break

#     else:
#         print("Invalid choice")


# # Q40. Task Management Application
# tasks = {}

# while True:
#     print("\n1.Add Task 2.View Tasks 3.Update Task 4.Delete Task")
#     print("5.Mark Completed 6.Filter Tasks 7.Exit")

#     choice = input("Enter choice: ")

#     if choice == '1':
#         tid = input("Enter task ID: ")
#         task = input("Enter task name: ")
#         tasks[tid] = {"task": task, "completed": False}
#         print("Task added")

#     elif choice == '2':
#         for tid, details in tasks.items():
#             print(tid, details)

#     elif choice == '3':
#         tid = input("Enter task ID: ")
#         if tid in tasks:
#             tasks[tid]["task"] = input("Enter updated task: ")
#             print("Task updated")
#         else:
#             print("Task not found")

#     elif choice == '4':
#         tid = input("Enter task ID: ")
#         if tid in tasks:
#             del tasks[tid]
#             print("Task deleted")
#         else:
#             print("Task not found")

#     elif choice == '5':
#         tid = input("Enter task ID: ")
#         if tid in tasks:
#             tasks[tid]["completed"] = True
#             print("Task completed")
#         else:
#             print("Task not found")

#     elif choice == '6':
#         print("1.Completed Tasks")
#         print("2.Pending Tasks")
#         status = input("Enter choice: ")

#         for tid, details in tasks.items():
#             if status == '1' and details["completed"]:
#                 print(tid, details)
#             elif status == '2' and not details["completed"]:
#                 print(tid, details)

#     elif choice == '7':
#         break

#     else:
#         print("Invalid choice")