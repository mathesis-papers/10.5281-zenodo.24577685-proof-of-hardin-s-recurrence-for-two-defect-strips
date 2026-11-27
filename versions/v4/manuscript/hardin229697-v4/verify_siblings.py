from fractions import Fraction
from collections import Counter
from itertools import product
import argparse
import json
from pathlib import Path


def canonical(word):
    names = {}
    return tuple(names.setdefault(color, len(names)) for color in word)


def convolution(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for first, value in enumerate(left):
        for second, other in enumerate(right):
            result[first + second] += value * other
    return result


def cube(polynomial):
    return convolution(convolution(polynomial, polynomial), polynomial)


def construct(width, orientation):
    words = list(product(range(3), repeat=width))
    representatives = sorted({canonical(word) for word in words})
    indices = {word: index for index, word in enumerate(representatives)}
    size = len(representatives)
    matrix = [[0] * (3 * size) for _ in range(3 * size)]
    initial = [0] * (3 * size)
    for word in words:
        cost = 0 if orientation == 'row' else sum(word[index] == word[index + 1] for index in range(width - 1))
        if cost <= 2:
            initial[cost * size + indices[canonical(word)]] += 1
    for first, left in enumerate(representatives):
        for right in words:
            if orientation == 'row':
                cost = sum(left[index] == right[index] for index in range(width))
                cost += sum(left[index + 1] == right[index] for index in range(width - 1))
            else:
                cost = sum(right[index] == right[index + 1] for index in range(width - 1))
                cost += sum(left[index + 1] == right[index] for index in range(width - 1))
            for spent in range(3):
                if spent + cost <= 2:
                    matrix[spent * size + first][(spent + cost) * size + indices[canonical(right)]] += 1
    return matrix, initial, size


def check_equivariance(width, orientation):
    words = list(product(range(3), repeat=width))
    signatures = {}
    for left in words:
        counts = Counter()
        for right in words:
            cost = sum(left[index + 1] == right[index] for index in range(width - 1))
            if orientation == 'row':
                cost += sum(left[index] == right[index] for index in range(width))
            else:
                cost += sum(right[index] == right[index + 1] for index in range(width - 1))
            if cost <= 2:
                counts[cost, canonical(right)] += 1
        representative = canonical(left)
        if representative in signatures:
            assert signatures[representative] == counts
        else:
            signatures[representative] = counts
    return len(words) ** 2


def exhaustive(height, length):
    cells = height * length
    accepted = 0
    words = [((), -1)]
    while words:
        prefix, maximum = words.pop()
        if len(prefix) < cells:
            for color in range(min(2, maximum + 1) + 1):
                words.append((prefix + (color,), max(maximum, color)))
            continue
        cost = sum(prefix[row * length + column] == prefix[row * length + column + 1]
                   for row in range(height) for column in range(length - 1))
        cost += sum(prefix[(row + 1) * length + column] == prefix[row * length + column + 1]
                    for row in range(height - 1) for column in range(length - 1))
        accepted += cost == 2
    return accepted


def read_table(path):
    return {int(line.split()[0]): int(line.split()[1]) for line in path.read_text().splitlines()
            if line.strip() and not line.lstrip().startswith('#')}


def advance(vector, matrix):
    return [sum(vector[row] * matrix[row][column] for row in range(len(vector))) for column in range(len(vector))]


def polynomial_divmod(numerator, denominator):
    remainder = list(map(Fraction, numerator))
    divisor = list(map(Fraction, denominator))
    while len(remainder) > 1 and remainder[-1] == 0:
        remainder.pop()
    quotient = [Fraction(0)] * max(1, len(remainder) - len(divisor) + 1)
    while len(remainder) >= len(divisor) and any(remainder):
        offset = len(remainder) - len(divisor)
        coefficient = remainder[-1] / divisor[-1]
        quotient[offset] = coefficient
        for index, value in enumerate(divisor):
            remainder[offset + index] -= coefficient * value
        while len(remainder) > 1 and remainder[-1] == 0:
            remainder.pop()
    return quotient, remainder


def main():
    parser = argparse.ArgumentParser(description='Exact rational generating functions for two-defect strip families.')
    parser.add_argument('--write', type=Path)
    arguments = parser.parse_args()
    cases = [('row', 1, [1, -2], 7), ('row', 2, [1, -3], 7),
             ('row', 3, [1, -5, 2], 11), ('row', 4, [1, -9, 15, -6], 18),
             ('column', 2, [1, -4], 4), ('column', 3, [1, -6], 5),
             ('column', 4, [1, -9], 5)]
    results = []
    for orientation, width, base, start in cases:
        matrix, initial, size = construct(width, orientation)
        vectors = [initial]
        for power in range(1, max(211, 3 * size + start)):
            vectors.append(advance(vectors[-1], matrix))
        denominator = cube(base)
        residual = [sum(value * vectors[start - 1 - offset][coordinate]
                        for offset, value in enumerate(denominator)) for coordinate in range(3 * size)]
        scalar_residuals = []
        current = residual
        for power in range(3 * size):
            scalar_residuals.append(sum(current[2 * size:]))
            current = advance(current, matrix)
        assert not any(scalar_residuals)
        values = [Fraction(sum(vector[2 * size:]), 6) for vector in vectors]
        if orientation == 'row' and width == 1:
            values[2] += Fraction(1, 2)
        if orientation == 'column' and width == 3:
            values[0] += Fraction(1, 2)
        assert all(value.denominator == 1 for value in values)
        values = [0] + list(map(int, values))
        numerator = convolution(values, denominator)[:start]
        while numerator[-1] == 0:
            numerator.pop()
        _, remainder = polynomial_divmod(numerator, base)
        assert any(remainder)
        gcd_left, gcd_right = list(map(Fraction, numerator)), list(map(Fraction, denominator))
        while any(gcd_right):
            _, next_remainder = polynomial_divmod(gcd_left, gcd_right)
            gcd_left, gcd_right = gcd_right, next_remainder
        assert len(gcd_left) == 1
        assert all(sum(denominator[offset] * values[length - offset] for offset in range(len(denominator))) == 0
                   for length in range(start, len(values)))
        results.append({'orientation':orientation, 'width':width, 'states':3*size,
                        'denominator_base':base, 'denominator':denominator,
                        'onset':start, 'numerator':numerator,
                        'remainder_mod_base':list(map(str,remainder)),
                        'vector_residual':residual, 'scalar_residuals':scalar_residuals,
                        'transition_pairs_checked':check_equivariance(width, orientation),
                        'minimal_eventual_order':len(denominator)-1,
                        'last_recurrence_failure':numerator[-1],
                        'initial_values':values[1:12], 'values':values})
    lookup = {(item['orientation'], item['width']): item for item in results}
    comparisons = []
    for height in range(1, 5):
        for length in range(1, 7):
            if height * length <= 12:
                value = exhaustive(height, length)
                assert value == lookup['row', height]['values'][length]
                comparisons.append({'height':height,'length':length,'value':value})
    base = Path(__file__).resolve().parent
    array_table = read_table(base / 'oeis-b229694.txt')
    table_comparisons = 0
    column_comparisons = 0
    diagonal = 2
    position = 1
    while position <= max(array_table):
        for height in range(1, diagonal):
            length = diagonal - height
            if position in array_table:
                expected = array_table[position]
                if height <= 4:
                    assert lookup['row', height]['values'][length] == expected
                    table_comparisons += 1
                if length == 1:
                    assert expected == 0
                elif length <= 4:
                    assert lookup['column', length]['values'][height] == expected
                if length <= 4:
                    column_comparisons += 1
            position += 1
        diagonal += 1
    for height, number in [(3, '229696'), (4, '229697')]:
        table = read_table(base / f'oeis-b{number}.txt')
        for length, value in table.items():
            assert lookup['row', height]['values'][length] == value
    assert lookup['column', 2]['values'][2] == 3
    assert 3 * (2 * 3 + 1) * 4 ** (3 - 1) == 336
    for item in results:
        item.pop('values')
    result = {'arithmetic':'exact integers and rational numbers', 'families':results,
              'canonical_enumerations':comparisons,
              'A229694_row_entries_checked':table_comparisons,
              'A229694_column_entries_checked':column_comparisons,
              'A229696_terms_checked':210,'A229697_terms_checked':210,
              'A229694_column_2_cross_reference':{'claimed_shift':1,'correct_shift':-1,
                                                'counterexample_height':2,'actual':3,'claimed':336},
              'coverage':'The matrix identities and Cayley-Hamilton propagation prove the stated recurrences for every index at or above each listed onset.'}
    text = json.dumps(result, indent=2) + '\n'
    if arguments.write:
        arguments.write.write_text(text)
    else:
        print(text,end='')


if __name__ == '__main__':
    main()
