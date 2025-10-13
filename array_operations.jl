# array_operations.jl
# This script demonstrates basic array operations in Julia.

# Define an example array
arr = [10, 20, 30, 40, 50]

println("Original Array: ", arr)

# Calculate the sum of the array elements
sum_result = sum(arr)
println("Sum of elements: ", sum_result)

# Calculate the mean of the array elements
mean_result = mean(arr)
println("Mean of elements: ", mean_result)

# Demonstrate with another array of different data type
float_arr = [1.5, 2.7, 3.2, 4.8, 5.1]
println("\nFloat Array: ", float_arr)
println("Sum of float elements: ", sum(float_arr))
println("Mean of float elements: ", mean(float_arr))