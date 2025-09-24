#Implementation of Diagonal Traversal Matrix
def diagonal_traversal(matrix):
    if not matrix or not matrix[0]:
        return []

    rows = len(matrix)
    cols = len(matrix[0])
    result = []

    # Traverse the upper triangle
    for col in range(cols):
        row = 0
        curr_col = col
        while row < rows and curr_col >= 0:
            result.append(matrix[row][curr_col])
            row += 1
            curr_col -= 1

    # Traverse the lower triangle
    for row in range(1, rows):
        col = cols - 1
        curr_row = row
        while curr_row < rows and col >= 0:
            result.append(matrix[curr_row][col])
            curr_row += 1
            col -= 1

    return result
# Example usage
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(diagonal_traversal(matrix))  # Output: [1, 2, 4, 7, 5, 3, 6, 8, 9]