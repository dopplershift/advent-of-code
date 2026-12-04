def solve(grid):
    max_x = max(loc[0] for loc in grid)
    max_y = max(loc[1] for loc in grid)
    n = 0
    for x, y in grid:
        for step in range(1, min(max_x - x, max_y - y) + 1):
            if ((x + step, y) in grid and
                (x, y + step) in grid and
                (x + step, y + step) in grid):
                n += 1
    return n


def solve_rotated(grid):
    n = 0
    grid_order = sorted(grid)
    for i, (x0, y0) in enumerate(grid_order):
        for x1, y1 in grid_order[i + 1:]:
            dx = x1 - x0
            dy = y1 - y0
            if ((x0 - dy, y0 + dx) in grid and (x1 - dy, y1 + dx) in grid):
                n += 1
    # Due to symmetry we count every square twice, so cut count in half
    return n // 2


def parse(data):
    return set((col, row)
               for row, line in enumerate(data.split('\n'))
               for col, c in enumerate(line) if c == '#')


def run(data):
    grid = parse(data)
    return solve(grid), solve_rotated(grid)


if __name__ == '__main__':
    from aocd.models import Puzzle

    assert solve(parse(r'''#...#
    .....
    .....
    .....
    #...#''')) == 1

    assert solve(parse(r'''.#..#
    .....
    .....
    .#..#
    .....''')) == 1

    assert solve(parse(r'''.....
    .....
    .##..
    .##..
    .....''')) == 1

    assert solve(parse(r'''#.###
    .##.#
    ##.##
    .#.#.
    .##.#''')) == 1

    assert solve(parse(r'''#..#
    .##.
    .##.
    #..#''')) == 2

    assert solve(parse(r'''#...#
    .....
    ..#.#
    .....
    #.#.#''')) == 2

    assert solve(parse(r'''#...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#''')) == 2

    assert solve(parse(r'''.##..
    .##.#
    .....
    #.##.
    ..##.''')) == 2

    assert solve(parse(r'''#.#.#
    .....
    #.#.#
    .....
    #.#.#''')) == 5

    assert solve(parse(r'''#####
    #####
    #####
    #####
    #####''')) == 30

    assert solve_rotated(parse(r'''#...#
    .....
    .....
    .....
    #...#''')) == 1

    assert solve_rotated(parse(r'''.#...
    ....#
    .....
    #....
    ...#.''')) == 1

    assert solve_rotated(parse(r'''..#..
    .....
    #...#
    .....
    ..#..''')) == 1

    assert solve_rotated(parse(r'''....#..
    .......
    #......
    .......
    ......#
    .......
    ..#....''')) == 1

    assert solve_rotated(parse(r'''#..#..#
    .......
    .......
    #..#..#
    .......
    .......
    #..#..#''')) == 6

    assert solve_rotated(parse(r'''..#....
    ....#..
    .#....#
    ...#...
    #....#.
    ..#....
    ....#..''')) == 6

    assert solve_rotated(parse(r'''#.###
    .##.#
    ##.##
    .#.#.
    .##.#''')) == 5

    assert solve_rotated(parse(r'''#######
    #######
    #######
    #######
    #######
    #######
    #######''')) == 196

    puz = Puzzle(2026, 3)
    part_a, part_b = run(puz.input_data)

    puz.answer_a = part_a
    print(f'Part 1: {puz.answer_a}')

    puz.answer_b = part_b
    print(f'Part 2: {puz.answer_b}')
