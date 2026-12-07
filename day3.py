def count_squares(grid):
    """
    [#.#.#]
    .....
    #.#.#
    .....
    #.#.#
    """
    result = 0

    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):
            #start square check
            if grid[r][c] == "#":
                for distance in range(1, min(rows - r, cols - c)):
                    if grid[r + distance][c] == "#" and grid[r][c + distance] == "#" and grid[r + distance][c + distance] == "#":
                        result += 1

    return result

def count_squares_rotated(grid):
    """
    .#...
    ....#
    .....
    #....
    ...#.
    """
    result = 0

    rows = len(grid)
    cols = len(grid[0])

    for r in range(rows):
        for c in range(cols):
            #start square check
            if grid[r][c] == "#":
                for distance in range(1, rows - r):
                    #check every combo of (a, b) vector
                    for i in range(distance):
                        if c - i < 0 or c + distance - i >= cols:
                            continue
                        a = i
                        b = distance - i
                        if grid[r + a][c + b] == "#" and grid[r + b][c - a] == "#" and grid[r + a + b][c - a + b] == "#":
                            result += 1

    return result

def main():
    with open("day3_input.txt") as f:
        grid = [line.strip() for line in f if line.strip()]

    print(count_squares_rotated(grid))

main()