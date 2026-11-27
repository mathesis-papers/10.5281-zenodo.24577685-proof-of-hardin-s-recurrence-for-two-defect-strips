import argparse
from collections import Counter
from itertools import product
import json
from pathlib import Path


COEFFICIENTS = [216, -1620, 5022, -8343, 8073, -4644, 1557, -288, 27]
BONDS = [(row, row) for row in range(4)] + [(row + 1, row) for row in range(3)]


def canonical(colors):
    names = {}
    return tuple(names.setdefault(color, len(names)) for color in colors)


def defects(left, right):
    return sum(left[first] == right[second] for first, second in BONDS)


def multiply(vector, matrix):
    return [sum(value * matrix[row][column] for row, value in enumerate(vector))
            for column in range(len(vector))]


def construct():
    columns = list(product(range(3), repeat=4))
    representatives = sorted({canonical(column) for column in columns})
    assert len(columns) == 81 and len(representatives) == 14
    indices = {column: index for index, column in enumerate(representatives)}
    blocks = [[[0] * 14 for _ in range(14)] for _ in range(3)]
    for row, left in enumerate(representatives):
        for right in columns:
            cost = defects(left, right)
            if cost <= 2:
                blocks[cost][row][indices[canonical(right)]] += 1
    for left in columns:
        counts = Counter((defects(left, right), indices[canonical(right)])
                         for right in columns)
        representative = indices[canonical(left)]
        for cost in range(3):
            assert [counts[cost, column] for column in range(14)] == blocks[cost][representative]
    matrix = [[0] * 42 for _ in range(42)]
    for spent in range(3):
        for cost in range(3 - spent):
            for row in range(14):
                for column in range(14):
                    matrix[14 * spent + row][14 * (spent + cost) + column] = blocks[cost][row][column]
    weights = [sum(canonical(column) == representative for column in columns)
               for representative in representatives]
    assert weights == [3] + [6] * 13
    initial = weights + [0] * 28
    return columns, representatives, blocks, matrix, initial


def labelled_prefix(columns, count):
    transitions = [[defects(left, right) for right in columns] for left in columns]
    current = [[1] * 81, [0] * 81, [0] * 81]
    values = []
    for length in range(1, count + 1):
        total = sum(current[2])
        assert total % 6 == 0
        values.append(total // 6)
        if length == count:
            break
        following = [[0] * 81 for _ in range(3)]
        for spent in range(3):
            for row, weight in enumerate(current[spent]):
                for column, cost in enumerate(transitions[row]):
                    if spent + cost <= 2:
                        following[spent + cost][column] += weight
        current = following
    return values


def exhaustive_canonical(length):
    count = 0
    for colors in product(range(3), repeat=4 * length):
        if canonical(colors) != colors:
            continue
        total = 0
        for column in range(length - 1):
            total += sum(colors[row * length + column] == colors[row * length + column + 1]
                         for row in range(4))
            total += sum(colors[(row + 1) * length + column] == colors[row * length + column + 1]
                         for row in range(3))
        count += total == 2
    return count


def main():
    parser = argparse.ArgumentParser(description='Exact finite certificate for Hardin\'s two-defect strip recurrence.')
    parser.add_argument('--oeis-table', type=Path)
    parser.add_argument('--write', type=Path)
    arguments = parser.parse_args()
    columns, representatives, blocks, matrix, initial = construct()
    vectors = [initial]
    for power in range(1, 210):
        vectors.append(multiply(vectors[-1], matrix))
    residual = [vectors[17][column] - sum(COEFFICIENTS[offset] * vectors[8 + offset][column]
                                        for offset in range(9)) for column in range(42)]
    assert residual == [0] * 42
    values = []
    for vector in vectors:
        total = sum(vector[28:42])
        assert total % 6 == 0
        values.append(total // 6)
    assert labelled_prefix(columns, 30) == values[:30]
    brute = [exhaustive_canonical(length) for length in range(1, 4)]
    assert brute == values[:3] == [0, 336, 6732]
    recurrence_residuals = []
    for length in range(18, 211):
        residual_value = values[length - 1] - sum(COEFFICIENTS[offset] * values[length - 10 + offset]
                                                for offset in range(9))
        assert residual_value == 0
        recurrence_residuals.append(residual_value)
    denominator = [1, -27, 288, -1557, 4644, -8073, 8343, -5022, 1620, -216]
    factor = [1, -9, 15, -6]
    expanded = [1]
    for repeat in range(3):
        result = [0] * (len(expanded) + 3)
        for left, coefficient in enumerate(expanded):
            for right, other in enumerate(factor):
                result[left + right] += coefficient * other
        expanded = result
    assert expanded == denominator
    numerator = [sum(denominator[offset] * ([0] + values)[degree - offset]
                     for offset in range(min(degree, 9) + 1)) for degree in range(18)]
    comparison = None
    if arguments.oeis_table:
        rows = [line.split() for line in arguments.oeis_table.read_text().splitlines()
                if line.strip() and not line.lstrip().startswith('#')]
        table = {int(index): int(value) for index, value in rows}
        assert sorted(table) == list(range(1, 211))
        assert all(values[index - 1] == value for index, value in table.items())
        comparison = {'first_index': 1, 'last_index': 210, 'matched_terms': 210}
    certificate = {
        'schema_version': 1,
        'column_representatives': representatives,
        'between_column_bonds': BONDS,
        'blocks_by_defect_cost': blocks,
        'state_order': '14*spent+representative_index; spent=0,1,2; representatives lexicographic',
        'initial': initial,
        'transfer': matrix,
        'coefficients_ascending_shift': COEFFICIENTS,
        'forward_vectors_8_through_17': vectors[8:18],
        'vector_identity_residual': residual,
        'values_1_through_210': values,
        'generating_function_denominator_ascending': denominator,
        'generating_function_numerator_ascending': numerator,
        'checks': {
            'all_labelled_column_pairs': 6561,
            'quotient_states': 42,
            'vector_identity_coordinates': 42,
            'unquotiented_transfer_first_index': 1,
            'unquotiented_transfer_last_index': 30,
            'row_major_exhaustive_lengths': [1, 2, 3],
            'row_major_exhaustive_values': brute,
            'recurrence_first_index': 18,
            'recurrence_last_index': 210,
            'oeis_table_comparison': comparison,
        },
    }
    if arguments.write:
        arguments.write.write_text(json.dumps(certificate, indent=2) + '\n')
    print(json.dumps({'result': 'PASS', 'checks': certificate['checks'],
                      'vector_identity_residual': residual,
                      'generating_function_numerator_ascending': numerator}, indent=2))


if __name__ == '__main__':
    main()
