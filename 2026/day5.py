from collections import deque
from functools import reduce
from itertools import product

def npresses(buttons, n):
    vals = set()

    for opts in product(buttons, repeat=n):
        val = reduce(lambda v, f: f(v), opts, initial=0)
        vals.add(val)
    return vals


def size_limit(buttons, n):
    limit = 10**4
    checked = set()
    vals = set()
    todo = deque((0, i) for i in range(len(buttons)))
    while todo:
        v, b = todo.popleft()
        if (v, b) not in checked:
            checked.add((v, b))
            newv = buttons[b](v)
            v = newv if newv < limit else v
            vals.add(v)
            todo.extend((v, i) for i in range(len(buttons)))
    return vals


def parse(data):
    buttons = []
    for code in data[1:-1].split('] ['):
        if code == 'oct':
            buttons.append(lambda v: int(oct(v)[2:]))
        elif code == 'bksp':
            buttons.append(lambda v: v // 10)
        elif code.startswith('/'):
            d = int(code[1:])
            buttons.append(lambda v, d=d: v // d)
        elif code.startswith('*'):
            m = int(code[1:])
            buttons.append(lambda v, m=m: v * m)
        elif '->' in code:
            a = code[0]
            b = code[-1]
            buttons.append(lambda v, a=a, b=b: int(str(v).replace(a, b)))
        else:
            n = int(code)
            buttons.append(lambda v, n=n: 10 * v + n)
    return buttons


def run(data):
    buttons = parse(data)
    return sum(npresses(buttons, 3)), sum(size_limit(buttons, 4))


if __name__ == '__main__':
    from aocd.models import Puzzle

    sample = '[9] [*9] [/2] [1->9] [oct] [bksp]'
    buttons = parse(sample)
    assert sum(npresses(buttons, 3)) == 4268
    assert sum(size_limit(buttons, 4)) == 35332647

    puz = Puzzle(2026, 5)
    part_a, part_b = run(puz.input_data)

    puz.answer_a = part_a
    print(f'Part 1: {puz.answer_a}')

    puz.answer_b = part_b
    print(f'Part 2: {puz.answer_b}')
