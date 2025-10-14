# Load the CSV file into a data frame
# Replace 'your_file.csv' with the actual path to your CSV file
data <- read.csv('your_file.csv')

# Print summary statistics for all columns
print('Summary Statistics:')
print(summary(data))

# Optionally, print the structure of the data frame
print('Data Structure:')
str(data)