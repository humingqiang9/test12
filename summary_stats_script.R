# R script to load a CSV file and print summary statistics
# Assumes the CSV file path is provided as an argument or hardcoded

# Load the data
# Replace 'your_file.csv' with the actual path to your CSV file
data <- read.csv("your_file.csv")

# Print the first few rows of the dataframe
print("First 6 rows:")
print(head(data))

# Print summary statistics for each column
print("Summary statistics:")
print(summary(data))

# Print the structure of the dataframe
print("Data structure:")
print(str(data))