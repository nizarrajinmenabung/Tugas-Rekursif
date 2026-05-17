# =========================
# KNAPSACK RECURSIVE
# =========================

weights = [2, 5, 6, 9, 12, 14, 20]
target = 30


def knapsack(index, current_weight, chosen):
    if current_weight == target:
        return chosen

    if current_weight > target or index >= len(weights):
        return None

    # ambil barang
    result = knapsack(
        index + 1,
        current_weight + weights[index],
        chosen + [weights[index]]
    )

    if result:
        return result

    # tidak ambil barang
    return knapsack(index + 1, current_weight, chosen)


# MAIN
solution = knapsack(0, 0, [])

if solution:
    print("Solusi ditemukan:")
    print(solution)
    print("Total =", sum(solution))
else:
    print("Tidak ada solusi.")