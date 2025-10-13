# 加载必要的库 (虽然对于基础绘图可能不需要)
# library(graphics) 

# 创建示例数据
categories <- c("A", "B", "C", "D")
values <- c(10, 25, 15, 30)

# 创建一个唯一的文件名用于保存R脚本
# 使用Sys.time()和sample函数生成一个部分随机的名称
random_number <- sample(1000:9999, 1)
script_filename <- paste0("plot_script_", random_number, ".r")

# 定义要保存到脚本文件的内容
script_content <- 'categories <- c("A", "B", "C", "D")
values <- c(10, 25, 15, 30)

# 绘制柱状图
barplot(values, names.arg = categories, main = "Simple Bar Chart", xlab = "Category", ylab = "Value")

# 可选：保存为图片文件
# png("my_barplot.png")
# barplot(values, names.arg = categories, main = "Simple Bar Chart", xlab = "Category", ylab = "Value")
# dev.off()
'

# 将内容写入随机命名的.r文件
cat(script_content, file=script_filename)

# 输出生成的文件名
cat("R script saved as:", script_filename, "\n")

# 执行生成的脚本以创建绘图
# source(script_filename)
