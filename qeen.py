# =========================
# N-QUEENS PROBLEM
# =========================

def is_safe(board, row, col, n):
    # cek kolom
    for i in range(row):
        if board[i] == col:
            return False

    # cek diagonal kiri
    for i in range(row):
        if abs(board[i] - col) == abs(i - row):
            return False

    return True


def solve_nqueen(board, row, n):
    if row == n:
        return True

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row] = col

            if solve_nqueen(board, row + 1, n):
                return True

    return False


def print_board(board, n):
    print("\nSolusi Papan:")
    for i in range(n):
        for j in range(n):
            if board[i] == j:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


# MAIN
n = int(input("Masukkan ukuran papan N: "))

board = [-1] * n

if solve_nqueen(board, 0, n):
    print_board(board, n)
else:
    print("Tidak ada solusi.")