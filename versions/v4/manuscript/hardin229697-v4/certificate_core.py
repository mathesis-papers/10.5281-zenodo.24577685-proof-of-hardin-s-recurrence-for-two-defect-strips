from itertools import product


def canonical(column):
    names = {}
    return tuple(names.setdefault(color, len(names)) for color in column)


def defect_count(left, right):
    horizontal = sum(left[row] == right[row] for row in range(4))
    diagonal = sum(left[row + 1] == right[row] for row in range(3))
    return horizontal + diagonal


columns = list(product(range(3), repeat=4))
representatives = sorted({canonical(column) for column in columns})
assert len(representatives) == 14
indices = {column: index for index, column in enumerate(representatives)}
transfer = [[0] * 42 for _ in range(42)]
for spent in range(3):
    for index, left in enumerate(representatives):
        for right in columns:
            cost = defect_count(left, right)
            if spent + cost <= 2:
                target = 14 * (spent + cost) + indices[canonical(right)]
                transfer[14 * spent + index][target] += 1
weights = [sum(canonical(column) == representative for column in columns)
           for representative in representatives]
assert weights == [3] + [6] * 13
vectors = [weights + [0] * 28]
for power in range(17):
    previous = vectors[-1]
    following = [sum(previous[row] * transfer[row][column]
                     for row in range(42)) for column in range(42)]
    vectors.append(following)
coefficients = [216, -1620, 5022, -8343, 8073, -4644, 1557, -288, 27]
residual = [vectors[17][column]
            - sum(coefficients[shift] * vectors[8 + shift][column]
                  for shift in range(9)) for column in range(42)]
assert residual == [0] * 42
print(residual)
