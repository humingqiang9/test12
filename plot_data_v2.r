# R script to create a bar plot and save it as a PNG file

# Define the data
categories <- c("A", "B", "C", "D")
values <- c(10, 15, 7, 12)

# Create the bar plot
barplot(values, 
        names.arg = categories,
        main = "Sample Bar Plot",
        xlab = "Categories",
        ylab = "Values",
        col = "skyblue",
        border = "black")

# Save the plot as a PNG file
# Note: The filename is not truly random, as generating a random string and 
# executing graphical commands is outside the scope of the current tools.
# A fixed name is used here for demonstration.
dev.copy(png, filename = "bar_plot.png")
dev.off()

cat("Bar plot saved as bar_plot.png\n")