# R script to create a bar chart and save it as a PNG file

# Define data
categories <- c("A", "B", "C", "D", "E")
values <- c(23, 45, 56, 78, 32)

# Create a bar plot
barplot(values,
        names.arg = categories,
        main = "Sample Bar Chart",
        xlab = "Categories",
        ylab = "Values",
        col = "skyblue",
        border = "black")

# Save the plot as a PNG file
# Note: Using a fixed name here for the plot itself, as the script name is the random part.
png("bar_chart.png")
barplot(values,
        names.arg = categories,
        main = "Sample Bar Chart",
        xlab = "Categories",
        ylab = "Values",
        col = "skyblue",
        border = "black")
dev.off() # Close the PNG device to save the file