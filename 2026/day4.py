from itertools import cycle

def total_inst(codes):
    return sum(min_inst(c) for c in codes)


def min_inst(code):
    for size in range(1, len(code) + 1):
        for pos in range(size):
            pos_chars = {code[i] for i in range(pos, len(code), size)}
            if len(pos_chars) > 2 or (len(pos_chars) == 2 and '?' not in pos_chars):
                break
        else:
            return size
    raise RuntimeError('Shouldnt be here!')
    return len(code)


def run(data):
    return total_inst(data.split('\n')), min_inst(data.replace('\n', ''))


if __name__ == '__main__':
    from aocd.models import Puzzle

    sample = r'''rgbrgbrgbr
    ?rv
    o??v???y
    ??bg?v??
    ??b?????
    ???'''

    assert total_inst(sample.split('\n')) == 16
    assert min_inst('rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r') == 16

    puz = Puzzle(2026, 4)
    part_a, part_b = run(puz.input_data)

    puz.answer_a = part_a
    print(f'Part 1: {puz.answer_a}')

    puz.answer_b = part_b
    print(f'Part 2: {puz.answer_b}')
