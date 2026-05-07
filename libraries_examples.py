# Write a Small Program:
# Create a Python script that:
# Imports the libraries
import pandas as pd
import matplotlib.pyplot as plt

# Demonstrates at least two useful functions or features of that library
# Create a simple DataFrame using pandas
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [25, 30, 35, 40],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']
}
df = pd.DataFrame(data)
# Display the DataFrame
print("DataFrame created using pandas:")
print(df)

# Use matplotlib to create a simple bar chart of ages
plt.bar(df['Name'], df['Age'], color='blue')
plt.xlabel('Name')  # Label for the x-axis
plt.ylabel('Age')   # Label for the y-axis
plt.title('Age of Individuals')  # Title for the chart
plt.show()  # Display the bar chart


# this program demonstrates the use of two popular Python libraries: pandas and matplotlib.
# pandas is used for data manipulation and analysis. In this example, we create a DataFrame
# to organize our data in a tabular format, which makes it easier to work with and analyze.
# matplotlib is a plotting library that allows us to create visualizations. Here, we use it to
# create a bar chart that visually represents the ages of the individuals in our DataFrame.