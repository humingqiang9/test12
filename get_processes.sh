#!/bin/bash

# Генерируем случайное имя файла, используя время в наносекундах
RANDOM_FILENAME="/workspace/process_list_$(date +%s%N).txt"

# Получаем список процессов и сохраняем в файл
ps aux > "$RANDOM_FILENAME"

echo "Список процессов сохранен в файл: $RANDOM_FILENAME"