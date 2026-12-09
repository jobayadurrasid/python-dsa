def calculate_total(transactions, index=0, total=0):
    if index == len(transactions):
        return total

    return calculate_total(
        transactions,
        index + 1,
        total + transactions[index]
    )


transactions = [100, 250, 300, 150]

print(calculate_total(transactions))  # 800