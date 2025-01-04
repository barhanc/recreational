from itertools import product

grid = """########
#..O.O.#
##@.O..#
#...O..#
#.#.O..#
#...O..#
#......#
########"""

grid = """##########
#..O..O.O#
#......O.#
#.OO..O.O#
#..O@..O.#
#O#..O...#
#O..O..O.#
#.OO.O.OO#
#....O...#
##########"""

grid = """##################################################
#.....OO..O..O.O..#....OOO..O...OO.....O....O....#
#.O#...#OO.....O.O.O....#..OO..OO.##.#......O#.#.#
#.....O.............O..O....OO#...O..O.......O...#
#...O..#..........#....O..#...O.OOO....OO........#
#O.##..OO....#O..OO#..#.#...OO.O....O#..O.O.O..OO#
#......#..O..O#.OOOO.O.OO...O#.OOO...#...#....OOO#
#.#......O.OO......OO.O.O....#.....O.O.O.OO.##OO.#
#.....OO..OOO...O........O...OO.O....O.O.....O...#
#..O#...O#.....OO...OO.OO.OO..........OOO.#.#..O.#
#....O....#.O......O......O#.OO.O..#O...#......OO#
#......O.#O...OO.....O..........#......O.O.......#
#O..#O#O.OO..O.O.#...#.O...O.#OO.....O.OO#OOO..O.#
#...OO#...OO..O..#.OO.##....O.O....#OO.O.........#
#..#.........O....OOO..#O..OOO.O....O.O...O......#
#.OO......O..O#.......O.O...OO........#.....O..O.#
#OO...O..O..O.O.OOO.........OO.....O.O.......O..##
#O...OOO......O........O#...........O.....O.OO..O#
#..OO.....#..O..#.OOO...O..O#....O.OO.#...O......#
#....#.O##.O..O...OO.O.O#.O.O#.#O.#O.OO...O......#
#O....O....O..O..##O....O.....O.O..OO..OOO.OO....#
#O.......O..#O.......O..O...O....O...OO.OO.#.....#
##.OO.OO#.O#.O.OO..OOO.O...#..#...O...O..#...O...#
#.O...O..#..OO.O..O..#O.OO...OOO.OO..O....O.....##
#.O..OO..O.OO#...O...OOO@..O.#O.OO.OO.....OO..O.O#
#..O....OO..#O..O.O.O...O..OO....OO..OO.#.#.O....#
#.##...O.O...OOOO.O.O..O.O..#O#.O..O.OO#..O......#
#OOO#..#.#.O##.....OO.O.O..#O..O...O.....OO....OO#
#..O.O...#........O..O.#....OOOO.....#..#O...O..##
#...O....OO......O.OO..O#O.O...#........O.O.#..O.#
#.....OO...#OO.O.OO.O#.O.O.#..........#...O....O.#
#..OO..#O.O..OO.O.O.O...O.O..OO.OO..OO.....O...O.#
##O.....O.#.O........O...OO..O#..........#....#O##
#.#O.....O.....O.OO.OOO.O............O.O...O#.#O.#
#.O..#.O....#.........#..OO.OO.#..OO.O.O.O.....O.#
#....OO#....O.O...O...O..O#..O.....O....O..O...O.#
#O...OO.O..#..O........O..#O.O#..#O#...O...O..#.##
#............O..#..#.O...O.##OO.....O.O..#.OO#.O.#
#....O....#........#O..O.O...............O.#..#..#
#O....OO...OO...#...O.....O.#O#.............O..O##
#..OOO......OOOO#.OO...OO#.O..O........OO.O.....O#
##.OOOO#..O.O......O......O....O...OO.OO.OOO.....#
#.O.#.#.O.#......O..OOO#O#OO..O...#O.O#.O..#.O...#
#O.OO..#OO......#.#.O#..O.O....OO....#O...O......#
#.O#...O...OO.O..O#..OO...#.O.O...O#.##O#....OOOO#
#..#........O..O...OO.#.....O..O...O#.OO..O.....O#
#.#.#.O....O..O..O...O.O.O..#..O.O..#...O..O.....#
#O.O....OO..O..O..O....O..O.OO...O.O.....O.#....##
#.OO....OO.....OO.......O...O..O.OO#..OO...O.O.#O#
##################################################"""

with open("input.txt") as file:
    moves = list(file.read())

grid = [list(row) for row in grid.split("\n")]
H, W = len(grid), len(grid[0])


def show(grid: list[list[str]]):
    for row in grid:
        print("".join(row))


robot = (0, 0)
for x, y in product(range(H), range(W)):
    if grid[x][y] == "@":
        robot = (x, y)
        break

print("Initial state")
show(grid)

for i, move in enumerate(moves):
    dx, dy = {"^": (-1, 0), ">": (0, +1), "v": (+1, 0), "<": (0, -1)}[move]

    x_i, y_i = robot
    x_f, y_f = robot

    while grid[x_f][y_f] in ("@", "O"):
        x_f, y_f = x_f + dx, y_f + dy

    if grid[x_f][y_f] == ".":
        while (x_f, y_f) != (x_i, y_i):
            grid[x_f][y_f], grid[x_f - dx][y_f - dy] = grid[x_f - dx][y_f - dy], grid[x_f][y_f]
            x_f, y_f = x_f - dx, y_f - dy
        robot = (x_i + dx, y_i + dy)

    print(f"\nMove {i}, {move}")
    show(grid)

gps = 0
for x, y in product(range(H), range(W)):
    if grid[x][y] == "O":
        gps += 100 * x + y
print(gps)
