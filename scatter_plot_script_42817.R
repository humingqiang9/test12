# Script to create a scatter plot and save it as a PNG file

# Generate some random data
set.seed(42)  # For reproducible results
x <- rnorm(100)
y <- 2 * x + rnorm(100, sd = 0.5)  # y is related to x with some noise

# Create a PNG file for the plot
png("scatter_plot_output.png")

# Create the scatter plot
plot(x, y,
     main = "Scatter Plot of X vs Y",
     xlab = "X Variable",
     ylab = "Y Variable",
     pch = 16,  # Use filled circles
     col = "blue" # Color the points blue
)

# Close the PNG device to save the file
dev.off()

cat("Scatter plot saved as 'scatter_plot_output.png'\n")