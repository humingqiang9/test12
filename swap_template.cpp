#include <iostream>
#include <fstream>
#include <string>
#include <random>

// 模板函数：交换两个变量的值
template<typename T>
void mySwap(T& a, T& b) {
    T temp = a;
    a = b;
    b = temp;
}

// 生成随机文件名的辅助函数
std::string generateRandomFileName(const std::string& extension = ".txt") {
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<> dis(0, 15); // 生成0-15的随机数，用于十六进制

    std::string filename = "random_";
    for(int i = 0; i < 8; ++i) {
        int val = dis(gen);
        if (val < 10) {
            filename += char('0' + val);
        } else {
            filename += char('a' + val - 10);
        }
    }
    filename += extension;

    return filename;
}

int main() {
    // 示例：交换两个整数
    int x = 5;
    int y = 10;
    std::cout << "交换前: x = " << x << ", y = " << y << std::endl;
    mySwap(x, y);
    std::cout << "交换后: x = " << x << ", y = " << y << std::endl;

    // 示例：交换两个字符串
    std::string str1 = "Hello";
    std::string str2 = "World";
    std::cout << "交换前: str1 = " << str1 << ", str2 = " << str2 << std::endl;
    mySwap(str1, str2);
    std::cout << "交换后: str1 = " << str1 << ", str2 = " << str2 << std::endl;

    // 将结果保存到一个随机命名的文件中
    std::string filename = generateRandomFileName(".txt");
    std::ofstream outFile(filename);
    if (outFile.is_open()) {
        outFile << "交换后的值:\n";
        outFile << "x = " << x << "\n";
        outFile << "y = " << y << "\n";
        outFile << "str1 = " << str1 << "\n";
        outFile << "str2 = " << str2 << "\n";
        outFile.close();
        std::cout << "结果已保存到文件: " << filename << std::endl;
    } else {
        std::cerr << "无法创建文件!" << std::endl;
        return 1;
    }

    return 0;
}