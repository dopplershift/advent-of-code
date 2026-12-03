from collections import Counter
from functools import reduce


def solve(ids):
    counts = Counter(ids)
    items = sorted(counts.items(), key=lambda i: i[1])
    least = reduce(lambda x, y: x * y[0], items[:3], initial=1)
    most = reduce(lambda x, y: x * y[0], items[-3:], initial=1)
    return most, least


def parse(data):
    return (int(i) for i in data.split('\n'))


def run(data):
    boxes = parse(data)
    return solve(boxes)


if __name__ == '__main__':
    from aocd.models import Puzzle

    sample = '''57
    57
    55
    57
    76
    78
    57
    45
    43
    78
    43
    76
    43
    78
    57
    45
    57
    76
    43
    43
    76'''

    test_a, test_b = solve(parse(sample))
    assert test_a == 186276
    assert test_b == 193050

    puz = Puzzle(2026, 1)
    part_a, part_b = run(puz.input_data)

    puz.answer_a = part_a
    print(f'Part 1: {puz.answer_a}')

    puz.answer_b = part_b
    print(f'Part 2: {puz.answer_b}')
