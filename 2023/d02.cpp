#include <map>
#include <numeric>
#include <ranges>
#include <sstream>
#include <string>
#include <string_view>
#include <vector>

#include "utils.hpp"

int part1() {
    int ans = 0, idx = 1;
    int R = 12, G = 13, B = 14;

    for (auto line : input()) {
        std::istringstream stream(line);
        std::string prev_token;
        std::string curr_token;

        int r = 0, g = 0, b = 0;
        bool possible = true;

        while (std::getline(stream, curr_token, ' ')) {
            if (curr_token.starts_with("red")) r = std::max(r, std::stoi(prev_token));
            if (curr_token.starts_with("green")) g = std::max(g, std::stoi(prev_token));
            if (curr_token.starts_with("blue")) b = std::max(b, std::stoi(prev_token));

            if (r > R || g > G || b > B) {
                possible = false;
                break;
            }

            prev_token = curr_token;
        }

        if (possible) ans += idx;
        idx++;
    }

    return ans;
}

int part2() {
    int ans = 0;

    for (auto line : input()) {
        std::istringstream stream(line);
        std::string prev_token;
        std::string curr_token;

        int r = 0, g = 0, b = 0;

        while (std::getline(stream, curr_token, ' ')) {
            if (curr_token.starts_with("red")) r = std::max(r, std::stoi(prev_token));
            if (curr_token.starts_with("green")) g = std::max(g, std::stoi(prev_token));
            if (curr_token.starts_with("blue")) b = std::max(b, std::stoi(prev_token));
            prev_token = curr_token;
        }
        ans += r * g * b;
    }

    return ans;
}

int main() {
    std::cout << "Part 1: " << part1() << std::endl;
    std::cout << "Part 2: " << part2() << std::endl;
}