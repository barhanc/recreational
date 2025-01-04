#include <fstream>
#include <iostream>
#include <vector>

std::vector<std::string> input(void) {
    std::string line;
    std::vector<std::string> lines;

    std::ifstream file("./in.txt");
    while (std::getline(file, line)) lines.push_back(line);

    return lines;
}