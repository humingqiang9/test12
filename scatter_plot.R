# Script for creating a scatter plot and saving it to a file with a random name

# Load required library (usually stats is loaded by default)
# library(stats) 

# Generate random data
set.seed(42)  # For reproducible random results, optional
x <- rnorm(100)  # 100 random numbers for x-axis
y <- rnorm(100)  # 100 random numbers for y-axis

# Create the scatter plot
plot(x, y, main="Scatter Plot of Random Data", xlab="X Variable", ylab="Y Variable")

# Generate a random filename
random_name <- paste0("scatter_plot_", sample(10000:99999, 1), ".png")

# Save the plot to a PNG file
png(filename = random_name)
plot(x, y, main="Scatter Plot of Random Data", xlab="X Variable", ylab="Y Variable")
dev.off()

cat("Scatter plot saved as:", random_name, "\n")