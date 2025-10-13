import random
import string
import os

def generate_random_filename(extension="txt"):
    """Генерирует случайное имя файла с указанным расширением."""
    random_name = ''.join(random.choices(string.ascii_letters + string.digits, k=10))
    filename = f"{random_name}.{extension}"
    return filename

if __name__ == "__main__":
    random_filename = generate_random_filename("txt")
    # Выводим имя файла, чтобы использовать его в bash-скрипте
    print(random_filename)