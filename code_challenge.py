# Word search grid (example)
grid = [
    "MMMSXXMASM",
    "MSAMXMSMSA",
    "AMXSXMAAMM",
    "MSAMASMSMX",
    "XMASAMXAMM",
    "XXAMMXXAMA",
    "SMSMSASXSS",
    "SAXAMASAAA",
    "MAMMMXMMMM",
    "MXMXAXMASX"
]

# Convert each string to a list of characters
grid = [list(row) for row in grid]

# Word to search
word = "XMAS"

# Directions: (dx, dy)
directions = [
    (0, 1),   # right
    (0, -1),  # left
    (1, 0),   # down
    (-1, 0),  # up
    (1, 1),   # down-right
    (1, -1),  # down-left
    (-1, 1),  # up-right
    (-1, -1)  # up-left
]

# Function to check word in a specific direction
def check_word(grid, word, row, col, dx, dy):
    for i in range(len(word)):
        r = row + dx * i
        c = col + dy * i
        if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]):
            return False
        if grid[r][c] != word[i]:
            return False
    return True

# Count all occurrences
count = 0
for row in range(len(grid)):
    for col in range(len(grid[0])):
        for dx, dy in directions:
            if check_word(grid, word, row, col, dx, dy):
                count += 1

print(f"{word} appears {count} times in the grid.")
