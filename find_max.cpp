#include <iostream>
#include <vector>
#include <algorithm>
#include <fstream>
#include <string>
#include <cstdlib>
#include <ctime>

int main() {
    // Пример массива
    std::vector<int> arr = {3, 7, 2, 9, 1};

    if (arr.empty()) {
        std::cout << "Массив пуст." << std::endl;
        return 1;
    }

    // Найти максимальное число
    int max_val = *std::max_element(arr.begin(), arr.end());

    // Сгенерировать случайное имя файла
    std::srand(std::time(0));
    int random_num = std::rand() % 10000;
    std::string filename = "max_result_" + std::to_string(random_num) + ".txt";

    // Записать результат в файл
    std::ofstream file(filename);
    if (file.is_open()) {
        file << max_val << std::endl;
        file.close();
        std::cout << "Максимальное значение " << max_val << " записано в файл " << filename << std::endl;
    } else {
        std::cout << "Не удалось создать файл." << std::endl;
        return 1;
    }

    return 0;
}