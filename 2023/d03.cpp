#include <set>
#include <vector>

#include "utils.hpp"

int part1() {
    auto board = input();
    int H = board.size();
    int W = board[0].size();

    std::set<std::pair<int, int>> seen;
    std::vector<std::pair<int, int>> moves = {{0, +1},  {0, -1},  {+1, 0},  {-1, 0},
                                              {+1, +1}, {+1, -1}, {-1, +1}, {-1, -1}};

    int sum = 0;

    for (int x = 0; x < H; x++) {
        for (int y = 0; y < W; y++) {
            if (board[x][y] != '.' && !std::isdigit(board[x][y])) {
                for (auto [dx, dy] : moves) {
                    int nx = x + dx;
                    int ny = y + dy;
                    if (nx < 0 || nx >= H || ny < 0 || ny >= W) {
                        continue;
                    }

                    int l = ny;
                    int r = ny;

                    while (l >= 0 && std::isdigit(board[nx][l])) {
                        l--;
                    }
                    while (r < W && std::isdigit(board[nx][r])) {
                        r++;
                    }

                    if (l != r && seen.find({l + 1, nx}) == seen.end()) {
                        l++, r--;
                        seen.insert({l, nx});
                        sum += std::stoi(board[nx].substr(l, r - l + 1), nullptr);
                    }
                }
            }
        }
    }

    return sum;
}

int part2() {
    auto board = input();
    int H = board.size();
    int W = board[0].size();

    std::set<std::pair<int, int>> seen;
    std::vector<std::pair<int, int>> moves = {{0, +1},  {0, -1},  {+1, 0},  {-1, 0},
                                              {+1, +1}, {+1, -1}, {-1, +1}, {-1, -1}};

    int sum = 0;
    std::vector<int> ratios;

    for (int x = 0; x < H; x++) {
        for (int y = 0; y < W; y++) {
            if (board[x][y] == '*') {
                ratios.clear();

                for (auto [dx, dy] : moves) {
                    int nx = x + dx;
                    int ny = y + dy;
                    if (nx < 0 || nx >= H || ny < 0 || ny >= W) {
                        continue;
                    }

                    int l = ny;
                    int r = ny;

                    while (l >= 0 && std::isdigit(board[nx][l])) {
                        l--;
                    }
                    while (r < W && std::isdigit(board[nx][r])) {
                        r++;
                    }

                    if (l != r && seen.find({l + 1, nx}) == seen.end()) {
                        l++, r--;
                        seen.insert({l, nx});
                        ratios.push_back(std::stoi(board[nx].substr(l, r - l + 1), nullptr));
                    }
                }

                if (ratios.size() == 2) {
                    sum += ratios[0] * ratios[1];
                }
            }
        }
    }

    return sum;
}

int main() {
    std::cout << "Part 1: " << part1() << std::endl;
    std::cout << "Part 2: " << part2() << std::endl;
}