import matplotlib.pyplot as plt

# English marks for four students
english_marks = [56, 78, 90, 34]

# Science marks for four students
science_marks = [65, 77, 54, 32]

# Maths marks for four students
maths_marks = [45, 67, 43, 41]

# Plotting
fig, ax = plt.subplots()
width = 0.2

# Bar positions
x = range(len(english_marks))

# Plotting bars for each subject
ax.bar(x, english_marks, width, label='English')
ax.bar([pos + width for pos in x], science_marks, width, label='Science')
ax.bar([pos + 2 * width for pos in x], maths_marks, width, label='Maths')

# Adding labels and title
ax.set_xlabel('Marks')
ax.set_ylabel('Subjects')
ax.set_title('Subject-wise Marks')
ax.set_xticks(x,labels=['Student 1', 'Student 2', 'Student 3', 'Student 4'])
#ax.set_xticklabels()
ax.legend()

# Display the plot
plt.show()
