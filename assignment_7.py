# import numpy as np

# # NUMPY PRACTICAL EXERCISES


# # Q1. How do you create a NumPy array from the list [1, 2, 3, 4, 5]?
# arr = np.array([1, 2, 3, 4, 5])
# print(arr)


# # Q2. What is the output of np.array([10, 20, 30, 40])[2]?
# arr = np.array([10, 20, 30, 40])
# print(arr[2])


# # Q3. Create a NumPy array containing integers from 1 to 10.
# arr = np.arange(1, 11)
# print(arr)


# # Q4. Create a NumPy array containing five zeros.
# arr = np.zeros(5)
# print(arr)


# # Q5. Create a 3 × 3 NumPy array containing only ones.
# arr = np.ones((3, 3))
# print(arr)


# # Q6. What is the shape of np.array([[1, 2, 3], [4, 5, 6]])?
# arr = np.array([[1, 2, 3], [4, 5, 6]])
# print(arr.shape)


# # Q7. What is the number of dimensions of np.array([[1, 2], [3, 4], [5, 6]])?
# arr = np.array([[1, 2], [3, 4], [5, 6]])
# print(arr.ndim)


# # Q8. Extract elements from index 1 to index 3.
# arr = np.array([10, 20, 30, 40, 50])
# print(arr[1:4])


# # Q9. Multiply every element by 10.
# arr = np.array([1, 2, 3, 4, 5])
# print(arr * 10)


# # Q10. Find sum, mean, maximum and minimum.
# arr = np.array([12, 5, 8, 20, 15])
# print("Sum:", np.sum(arr))
# print("Mean:", np.mean(arr))
# print("Maximum:", np.max(arr))
# print("Minimum:", np.min(arr))


# # Q11. Extract only the even numbers.
# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
# print(arr[arr % 2 == 0])


# # Q12. Sort the array in ascending order.
# arr = np.array([5, 2, 8, 1, 9, 3])
# print(np.sort(arr))


# # Q13. Find indices of elements greater than 50.
# arr = np.array([10, 60, 30, 80, 45, 90])
# print(np.where(arr > 50))


# # Q14. Reshape the array into a 2 × 3 array.
# arr = np.array([1, 2, 3, 4, 5, 6])
# print(arr.reshape(2, 3))


# # Q15. Perform element-wise addition, subtraction, multiplication and division.
# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])

# print("Addition:", a + b)
# print("Subtraction:", a - b)
# print("Multiplication:", a * b)
# print("Division:", a / b)


# # Q16. Perform matrix multiplication.
# a = np.array([[1, 2], [3, 4]])
# b = np.array([[5, 6], [7, 8]])
# print(np.dot(a, b))


# # Q17. Find the transpose of [[1, 2, 3], [4, 5, 6]].
# arr = np.array([[1, 2, 3], [4, 5, 6]])
# print(arr.T)


# # Q18. Replace all values greater than 3 with 100.
# arr = np.array([1, 2, 3, 4, 5])
# arr[arr > 3] = 100
# print(arr)


# # Q19. Create a 5 × 5 array containing numbers from 1 to 25
# # and extract the second row and third column.
# arr = np.arange(1, 26).reshape(5, 5)
# print("Array:\n", arr)
# print("Second Row:", arr[1])
# print("Third Column:", arr[:, 2])


# # Q20. Find row sums, column sums, overall mean
# # and elements greater than 45.
# arr = np.array([[10, 20, 30],
#                 [40, 50, 60],
#                 [70, 80, 90]])

# print("Row Sums:", np.sum(arr, axis=1))
# print("Column Sums:", np.sum(arr, axis=0))
# print("Overall Mean:", np.mean(arr))
# print("Elements > 45:", arr[arr > 45])


# # Q21. Create an array containing all even numbers from 2 to 20.
# arr = np.arange(2, 21, 2)
# print(arr)


# # Q22. Create an array containing 10 equally spaced values between 0 and 1.
# arr = np.linspace(0, 1, 10)
# print(arr)


# # Q23. Find the index of the maximum value.
# arr = np.array([3, 7, 2, 9, 4, 8])
# print(np.argmax(arr))


# # Q24. Reverse the array.
# arr = np.array([10, 20, 30, 40, 50])
# print(arr[::-1])


# # Q25. Find the unique values.
# arr = np.array([1, 2, 2, 3, 4, 4, 5])
# print(np.unique(arr))


# # Q26. Count how many elements are greater than 25.
# arr = np.array([10, 30, 15, 40, 25, 50])
# print(np.sum(arr > 25))


# # Q27. Convert the 1D array into a 3 × 3 array.
# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
# print(arr.reshape(3, 3))


# # Q28. Flatten the array into a 1D array.
# arr = np.array([[1, 2], [3, 4], [5, 6]])
# print(arr.flatten())


# # Q29. Concatenate two arrays.
# a = np.array([1, 2, 3])
# b = np.array([4, 5, 6])
# print(np.concatenate((a, b)))


# # Q30. Split the array into three equal parts.
# arr = np.array([1, 2, 3, 4, 5, 6])
# print(np.split(arr, 3))


# # Q31. Find the standard deviation.
# arr = np.array([10, 20, 30, 40, 50])
# print(np.std(arr))


# # Q32. Find the variance.
# arr = np.array([2, 4, 6, 8, 10])
# print(np.var(arr))


# # Q33. Calculate the cumulative sum.
# arr = np.array([1, 2, 3, 4, 5])
# print(np.cumsum(arr))


# # Q34. Calculate the cumulative product.
# arr = np.array([1, 2, 3, 4, 5])
# print(np.cumprod(arr))


# # Q35. Replace all odd numbers with -1.
# arr = np.array([1, 2, 3, 4, 5, 6, 7])
# arr[arr % 2 != 0] = -1
# print(arr)


# # Q36. Find the maximum value in each row.
# arr = np.array([[1, 5, 3],
#                 [8, 2, 6],
#                 [4, 9, 7]])
# print(np.max(arr, axis=1))


# # Q37. Find the minimum value in each column.
# arr = np.array([[5, 2, 8],
#                 [1, 7, 3],
#                 [6, 4, 9]])
# print(np.min(arr, axis=0))


# # Q38. Create a 4 × 4 identity matrix.
# arr = np.eye(4)
# print(arr)


# # Q39. Generate a 3 × 3 matrix of random integers between 1 and 20.
# arr = np.random.randint(1, 21, size=(3, 3))
# print(arr)


# # Q40. Find the elements that are common to both arrays.
# a = np.array([1, 2, 3, 4, 5])
# b = np.array([3, 4, 5, 6, 7])
# print(np.intersect1d(a, b))

# # STUDENT DATASET EXERCISES

# students = np.array([
#     [18, 85, 90],
#     [19, 78, 82],
#     [17, 92, 88],
#     [20, 65, 70],
#     [18, 88, 95]
# ])


# # Q41. Get the shape of the matrix.
# print(students.shape)


# # Q42. Find the average age of students.
# print(np.mean(students[:, 0]))


# # Q43. Extract the Math marks of all students.
# print(students[:, 1])


# # Q44. Find the highest Science mark.
# print(np.max(students[:, 2]))


# # Q45. Get the details of students who scored more than 90 in Math.
# print(students[students[:, 1] > 90])


# # Q46. Increase the Math marks of all students by 5.
# students[:, 1] = students[:, 1] + 5
# print(students)


# # Q47. Find how many students are younger than 19.
# print(np.sum(students[:, 0] < 19))


# # Q48. Calculate the average marks in each subject (column-wise mean).
# print("Math Average:", np.mean(students[:, 1]))
# print("Science Average:", np.mean(students[:, 2]))


# # Q49. Get the data of students who scored at least 80 in both subjects.
# print(students[(students[:, 1] >= 80) &
#                (students[:, 2] >= 80)])


# # Q50. Replace all Science marks below 75 with 0.
# students[students[:, 2] < 75, 2] = 0
# print(students)