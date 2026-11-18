import numpy as np

marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [88, 92, 79],
    [55, 65, 70]
])

print("Marks:\n", marks)
print("Shape:", marks.shape)
print("Data Type:", marks.dtype)
print("Size:", marks.size)


print("First two students, last subject:")
print(marks[:2, -1])


student_avg = np.mean(marks, axis=1)
print("Student averages:", np.round(student_avg, 2))


subject_avg = np.mean(marks, axis=0)
print("Subject averages:", np.round(subject_avg, 2))

grace_marks = marks + 5
print(grace_marks)


weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(marks, weights)
print("Weighted scores:", weighted_scores)


numbers = np.arange(12)
print("Original array:", numbers)

reshaped = numbers.reshape(3, 4)
print("Reshaped array:\n", reshaped)




print("Shape:", marks.shape)
print("Student averages:", np.round(np.mean(marks, axis=1), 2))
print("Subject averages:", np.round(np.mean(marks, axis=0), 2))

weights = np.array([0.3, 0.3, 0.4])
print("Weighted scores:", np.dot(marks, weights))
