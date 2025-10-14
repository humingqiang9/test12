import random
import string
import json

def calculate_mean_and_save(data, output_dir="/workspace/matlab_function_python"):
    """
    Вычисляет среднее значение списка чисел и сохраняет его в файл со случайным именем.

    Args:
        data (list): Список чисел.
        output_dir (str): Директория для сохранения файла (по умолчанию текущая).

    Returns:
        str: Имя созданного файла.
    """
    if not data:
        raise ValueError("Список данных пуст")

    mean_value = sum(data) / len(data)

    # Генерация случайного имени файла
    random_filename = "mean_output_" + ''.join(random.choices(string.ascii_letters + string.digits, k=8)) + ".json"
    filepath = f"{output_dir}/{random_filename}"

    # Сохранение результата в файл
    with open(filepath, 'w') as f:
        json.dump({"mean": mean_value}, f)

    print(f"Среднее значение {mean_value} сохранено в файл {filepath}")
    return random_filename

# Пример использования
if __name__ == "__main__":
    sample_data = [10, 20, 30, 40, 50]
    output_file = calculate_mean_and_save(sample_data)