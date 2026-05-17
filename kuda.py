# =========================
# KNIGHT'S TOUR
# =========================

N = 8

move_x = [2, 1, -1, -2, -2, -1, 1, 2]
move_y = [1, 2, 2, 1, -1, -2, -2, -1]


def is_safe(x, y, board):
    return 0 <= x < N and 0 <= y < N and board[x][y] == -1


def solve_knight(board, x, y, movei):
    if movei == N * N:
        return True

    for k in range(8):
        next_x = x + move_x[k]
        next_y = y + move_y[k]

        if is_safe(next_x, next_y, board):
            board[next_x][next_y] = movei

            if solve_knight(board, next_x, next_y, movei + 1):
                return True

            board[next_x][next_y] = -1

    return False


def print_board(board):
    print("\nKnight Tour Solution:")
    for row in board:
        for col in row:
            print(f"{col:2}", end=" ")
        print()


# MAIN
start_x = int(input("Posisi awal X (0-7): "))
start_y = int(input("Posisi awal Y (0-7): "))

board = [[-1 for _ in range(N)] for _ in range(N)]

board[start_x][start_y] = 0

if solve_knight(board, start_x, start_y, 1):
    print_board(board)
else:
    print("Tidak ada solusi.")