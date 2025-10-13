#include <iostream>
#include <fstream>
#include <string>
#include <random>

// Template function to swap two variables
template<typename T>
void swap(T& a, T& b) {
    T temp = a;
    a = b;
    b = temp;
}

int main() {
    // Example usage with integers
    int x = 5, y = 10;
    std::cout << "Before swap: x = " << x << ", y = " << y << std::endl;
    swap(x, y);
    std::cout << "After swap: x = " << x << ", y = " << y << std::endl;

    // Generate a random filename
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<> dis(10000, 99999);
    std::string filename = "swap_code_" + std::to_string(dis(gen)) + ".cpp";

    // Write the code to the file
    std::ofstream file(filename);
    if (file.is_open()) {
        file << "#include <iostream>\n";
        file << "#include <fstream>\n";
        file << "#include <string>\n";
        file << "#include <random>\n\n";
        file << "// Template function to swap two variables\n";
        file << "template<typename T>\n";
        file << "void swap(T& a, T& b) {\n";
        file << "    T temp = a;\n";
        file << "    a = b;\n";
        file << "    b = temp;\n";
        file << "}\n\n";
        file << "int main() {\n";
        file << "    // Example usage with integers\n";
        file << "    int x = 5, y = 10;\n";
        file << "    std::cout << \"Before swap: x = \" << x << \", y = \" << y << std::endl;\n";
        file << "    swap(x, y);\n";
        file << "    std::cout << \"After swap: x = \" << x << \", y = \" << y << std::endl;\n";
        file << "    return 0;\n";
        file << "}";
        file.close();
        std::cout << "Code saved to file: " << filename << std::endl;
    } else {
        std::cerr << "Error: Could not open file for writing." << std::endl;
        return 1;
    }

    return 0;
}