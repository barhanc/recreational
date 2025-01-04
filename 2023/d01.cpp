#include <map>
#include <numeric>
#include <ranges>
#include <vector>

#include "utils.hpp"

int fn1(const std::string chars) {
    auto is_not_digit = [](unsigned char c) { return (bool)!std::isdigit(c); };
    int a = (chars | std::views::drop_while(is_not_digit)).front() - '0';
    int b = (chars | std::views::reverse | std::views::drop_while(is_not_digit)).front() - '0';
    return a * 10 + b;
}

int part1() {
    auto lines = input();
    auto values = lines | std::views::transform(fn1);
    auto answer = std::accumulate(values.begin(), values.end(), 0);
    return answer;
}

int get_digit(std::string::const_iterator beg, std::string::const_iterator end) {
    if (std::isdigit(*beg)) return *beg - '0';

    const std::map<std::string, int> numbers = {
        {"one", 1}, {"two", 2},   {"three", 3}, {"four", 4}, {"five", 5},
        {"six", 6}, {"seven", 7}, {"eight", 8}, {"nine", 9},
    };

    for (const auto& [key, val] : numbers) {
        auto it = beg;
        auto jt = key.begin();
        while (jt != key.end() && it != end && *it == *jt) it++, jt++;
        if (jt == key.end()) return val;
    }

    return -1;
}

int fn2(const std::string chars) {
    std::vector<int> nums;
    for (auto it = chars.begin(); it != chars.end(); it++) {
        int n = get_digit(it, chars.end());
        if (n != -1) nums.push_back(n);
    }

    return nums.front() * 10 + nums.back();
}

int part2() {
    auto lines = input();
    auto values = lines | std::views::transform(fn2);
    auto answer = std::accumulate(values.begin(), values.end(), 0);
    return answer;
}

int main() {
    std::cout << "Part 1: " << part1() << std::endl;
    std::cout << "Part 2: " << part2() << std::endl;
}