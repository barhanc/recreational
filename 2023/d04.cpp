#include <numeric>
#include <set>
#include <sstream>

#include "utils.hpp"

int part1() {
    int sum = 0;

    for (auto line : input()) {
        std::istringstream stream(line);
        std::string token;

        bool flag = true;
        std::set<int> win;

        int points = 0;

        while (stream >> token) {
            if (token == "|") {
                flag = false;
                continue;
            }
            if (flag) {
                win.insert(std::stoi(token));
            } else {
                int x = std::stoi(token);
                if (win.find(x) != win.end()) {
                    points = points == 0 ? 1 : points * 2;
                }
            }
        }

        sum += points;
    }

    return sum;
}

int part2() {
    auto _input = input();
    std::vector<int> cards(_input.size());
    int i = 0;

    for (auto line : _input) {
        std::istringstream stream(line);
        std::string token;

        bool flag = true;
        std::set<int> win;

        cards[i]++;
        int next = 0;

        while (stream >> token) {
            if (token == "|") {
                flag = false;
                continue;
            }

            if (flag) {
                win.insert(std::stoi(token));
            } else if (win.find(std::stoi(token)) != win.end()) {
                next++;
            }
        }

        for (int j = 1; j <= next; j++) {
            cards[i + j] += cards[i];
        }
        i++;
    }

    return std::accumulate(cards.begin(), cards.end(), 0);
}

int main() {
    std::cout << "Part 1: " << part1() << std::endl;
    std::cout << "Part 2: " << part2() << std::endl;
}