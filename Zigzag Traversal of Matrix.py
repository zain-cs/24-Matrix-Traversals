#Implementation of Zigzag traversal of matrix in Python
def zigzag_traversal(matrix):
    result = []
    rows = len(matrix)
    for i in range(rows):
        if i % 2 == 0:
            result.extend(matrix[i])
        else:
            result.extend(reversed(matrix[i]))
    return result
# Example usage
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(zigzag_traversal(matrix))  # Output: [1, 2, 3, 6, 5, 4, 7, 8, 9]