def find_duplicate_indices(transactions):
    duplicates = []
    n = len(transactions)
    for i in range(n):
        for j in range(i + 1, n):
            if transactions[i] == transactions[j]:
                duplicates.append((i, j))
    return duplicates

# Example
transactions = [101, 203, 101, 404, 203]
print(find_duplicate_indices(transactions))  # Output: [(0, 2), (1, 4)]
