class Simulator:
    def __init__(self, row: int, col: int, dir: str, board: list[list[str]]):
        self.board = board
        self.H, self.W = len(board), len(board[0])

        self.row = row
        self.col = col
        self.dir = dir

        self.row0 = row
        self.col0 = col
        self.dir0 = dir

        self.visited = {(row, col)}
        self.states = {(row, col, dir)}

        self.first = True

    def reset(self):
        self.visited = {(self.row0, self.col0)}
        self.row = self.row0
        self.col = self.col0
        self.dir = self.dir0

    def show(self):
        print("=" * len(board[0]))
        for i, line in enumerate(board):
            if i == self.row:
                print(line[: self.col] + [self.dir] + line[self.col + 1 :])
            else:
                print(line)

        print("=" * len(board[0]))

    def step(self) -> bool:
        nxt_row = self.row + {">": 0, "v": +1, "<": 0, "^": -1}[self.dir]
        nxt_col = self.col + {">": +1, "v": 0, "<": -1, "^": 0}[self.dir]

        if not (0 <= nxt_row < self.H) or not (0 <= nxt_col < self.W):
            return 1

        if self.board[nxt_row][nxt_col] == ".":
            self.row, self.col = nxt_row, nxt_col
            self.visited.add((nxt_row, nxt_col))

        elif self.board[nxt_row][nxt_col] == "#":
            self.dir = self.dir = {">": "v", "v": "<", "<": "^", "^": ">"}[self.dir]

        if (self.row, self.col, self.dir) in self.states:
            return 2
        self.states.add((self.row, self.col, self.dir))

        return 0


with open("input.txt") as f:
    board = [list(line) for line in f.read().split("\n")]

h, w = len(board), len(board[0])

# Ex.1.
for i in range(h):
    for j in range(w):
        if any(board[i][j] == c for c in ("<", ">", "^", "v")):
            sim = Simulator(i, j, board[i][j], board)
            board[i][j] = "."
            break

while True:
    f = sim.step()
    if f > 0:
        break

row0, col0, dir0 = sim.row0, sim.col0, sim.dir0
print(len(visited := sim.visited))

# Ex.2.
ans = 0
for row, col in visited - {(row0, col0)}:
    board[row][col] = "#"
    sim = Simulator(row0, col0, dir0, board)

    while True:
        f = sim.step()
        if f > 0:
            break

    ans += f == 2
    board[row][col] = "."

print(ans)
