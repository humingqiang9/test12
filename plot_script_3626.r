categories <- c("A", "B", "C", "D")
values <- c(10, 25, 15, 30)

# 绘制柱状图
barplot(values, names.arg = categories, main = "Simple Bar Chart", xlab = "Category", ylab = "Value")

# 可选：保存为图片文件
# png("my_barplot.png")
# barplot(values, names.arg = categories, main = "Simple Bar Chart", xlab = "Category", ylab = "Value")
# dev.off()
