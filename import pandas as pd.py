import pandas as pd
import matplotlib.pyplot as plt

# Data
data = {'English': [56, 78, 90, 34],
        'Science': [65, 77, 54, 32],
        'Maths': [45, 67, 43, 41]}

# Create a DataFrame
df = pd.DataFrame(data)

# Plotting
ax = df.plot(kind='bar', width=0.8, figsize=(8, 6))

# Adding labels and title
ax.set_xlabel('Students')
ax.set_ylabel('Marks')
ax.set_title('Subject-wise Marks')

# Set x-axis tick labels
ax.set_xticklabels(['Student 1', 'Student 2', 'Student 3', 'Student 4'], rotation=45, ha='right')

# Display the plot
plt.show()