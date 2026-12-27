import numpy as np

# 4x4 matrix representing marks of 4 students
student_scores = np.array([
    [85, 90, 78, 88],
    [92, 85, 80, 75],
    [78, 95, 88, 82],
    [88, 87, 92, 90]
])

# Calculate average marks for each subject
averages = np.mean(student_scores, axis=0)

# Subject names
subjects = ['Math', 'Science', 'English', 'History']

# Display average marks
for i in range(4):
    print(subjects[i], "Average:", averages[i])

# Find subject with highest average
highest = np.argmax(averages)

print("\nSubject with highest average:", subjects[highest])
print("Highest average score:", averages[highest])
