#!/usr/bin/env Rscript

# Генерация случайных данных
set.seed(42)  # Для воспроизводимости
n <- 100
x <- rnorm(n)
y <- 2 * x + rnorm(n, sd = 0.5)

# Создание диаграммы рассеяния
plot(x, y, main = "Диаграмма рассеяния", xlab = "X", ylab = "Y")

# Генерация случайного имени файла
random_name <- paste0(sample(c(letters, LETTERS, 0:9), 10, replace = TRUE), collapse = "")
file_name <- paste0("/workspace/", random_name, ".png")

# Сохранение графика в файл
png(file_name)
plot(x, y, main = "Диаграмма рассеяния", xlab = "X", ylab = "Y")
dev.off()

cat("График сохранен в файл:", file_name, "\n")