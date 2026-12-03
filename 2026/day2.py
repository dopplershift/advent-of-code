from collections import Counter

waypoints = 'roygbv'
region = waypoints * 2

def walk(prog):
    dist = 0
    loc = 0
    for step in prog:
        nx = region[loc + 1:].find(step) + 1
        #print(step, loc, nx)
        dist += nx
        loc = (loc + nx) % len(waypoints)
    return dist


def maximize(prog):
    prog = Counter(prog)
    dist = 0
    loc = 0
    while prog.total():
        for step in range(6, 0, -1):
            nx = loc + step
            c = region[nx]
            if prog.get(c, 0):
                prog[c] -= 1
                dist += step
                loc = (loc + step) % len(waypoints)
                break
    return dist


def run(data):
    return walk(data), maximize(data)


if __name__ == '__main__':
    from aocd.models import Puzzle

    assert walk('obbvb') == 16
    assert walk('roygbv') == 11
    assert walk('vbgyor') == 30
    assert walk('vvvvvv') == 35

    assert maximize('rybryb') == 32
    assert maximize('vrvbvg') == 33
    assert maximize('groovyyoyo') == 55
    assert maximize('roygbvroygbvroygbv') == 103

    puz = Puzzle(2026, 2)
    part_a, part_b = run(puz.input_data)

    puz.answer_a = part_a
    print(f'Part 1: {puz.answer_a}')

    puz.answer_b = part_b
    print(f'Part 2: {puz.answer_b}')
