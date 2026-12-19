import os

N = 8


def read_piece(path):
    rows = []
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                cells = line.split()
                if cells:
                    rows.append(cells)
    except OSError:
        return []
    return rows


def fits(board, piece, r, c):
    if r + len(piece) > N or c + max(len(row) for row in piece) > N:
        return False
    for i, row in enumerate(piece):
        for j, cell in enumerate(row):
            if cell != "0" and board[r + i][c + j] != "0":
                return False
    return True


def place(board, piece, r, c):
    for i, row in enumerate(piece):
        for j, cell in enumerate(row):
            if cell != "0":
                board[r + i][c + j] = cell


folder = input().strip()
board = [["0"] * N for _ in range(N)]
used = 0
for name in sorted(os.listdir(folder)):
    if not name.endswith(".txt"):
        continue
    piece = read_piece(os.path.join(folder, name))
    if not piece:
        continue
    done = False
    for r in range(N):
        for c in range(N):
            if fits(board, piece, r, c):
                place(board, piece, r, c)
                used += 1
                done = True
                break
        if done:
            break

try:
    with open(folder + ".txt", "w", encoding="utf-8") as f:
        f.write(f"We use {used} pieces of puzzles.\n")
        for row in board:
            f.write(" ".join(row) + "\n")
except OSError:
    print("Cannot write the result file.")
