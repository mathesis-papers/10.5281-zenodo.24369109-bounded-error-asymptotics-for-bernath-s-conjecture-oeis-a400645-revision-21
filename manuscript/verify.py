import argparse
import hashlib
import json
from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path


def root_binary(value, power):
    if power == 1:
        return value
    lower = 0
    upper = 1 << ((value.bit_length() + power - 1) // power)
    while upper - lower > 1:
        middle = (lower + upper) // 2
        if middle ** power <= value:
            lower = middle
        else:
            upper = middle
    return lower


def root_newton(value, power):
    if value == 0 or power == 1:
        return value
    estimate = 1 << ((value.bit_length() + power - 1) // power)
    while True:
        updated = ((power - 1) * estimate + value // estimate ** (power - 1)) // power
        if updated >= estimate:
            break
        estimate = updated
    while estimate ** power > value:
        estimate -= 1
    while (estimate + 1) ** power <= value:
        estimate += 1
    return estimate


def rounded_root(value, power, rule):
    assert value >= 0 and power >= 1
    result = root_newton(value, power)
    if rule == 'ceiling':
        return result + (result ** power < value)
    if rule == 'nearest':
        left = 2 ** power * value
        right = (2 * result + 1) ** power
        assert left != right
        return result + (left > right)
    assert rule == 'floor'
    return result


def append_term(window, family, power, rule):
    radicand = sum(value ** power for value in window)
    if family == 'B':
        radicand -= 2 * window[0] ** power
    result = rounded_root(radicand, power, rule)
    assert result >= window[-1]
    return window[1:] + [result]


def orbit(seed, family, power, rule, length):
    values = list(seed)
    memory = len(seed)
    while len(values) < length:
        values.append(append_term(values[-memory:], family, power, rule)[-1])
    return values


def cutoff(multiplier, power, rule):
    height = 0
    while rounded_root(multiplier * (height + 1) ** power, power, rule) == height + 1:
        height += 1
    return height


def classify(seed, family, power, rule):
    memory = len(seed)
    multiplier = memory if family == 'A' else memory - 2
    threshold = cutoff(multiplier, power, rule)
    window = list(seed)
    maximum = window[-1]
    if maximum > threshold:
        return 'escape', 0, threshold
    limit = memory * (threshold - maximum + 1)
    for steps in range(1, limit + 1):
        window = append_term(window, family, power, rule)
        if window[-1] > threshold:
            return 'escape', steps, threshold
        if len(set(window)) == 1 and rounded_root(multiplier * window[-1] ** power, power, rule) == window[-1]:
            return 'constant', steps, threshold
    raise AssertionError(('decision bound', seed, family, power, rule))


def polynomial(value, memory, family):
    coefficients = [1] * memory
    if family == 'B':
        coefficients[0] = -1
    return value ** memory - sum(coefficients[index] * value ** index for index in range(memory))


def rate_interval(memory, family, power, bits=90):
    lower, upper = Fraction(1), Fraction(2)
    for unused in range(bits):
        middle = (lower + upper) / 2
        if polynomial(middle ** power, memory, family) < 0:
            lower = middle
        else:
            upper = middle
    assert polynomial(lower ** power, memory, family) < 0
    assert polynomial(upper ** power, memory, family) > 0
    def encode(value):
        digits = []
        numerator = value.numerator
        while numerator:
            numerator, remainder = divmod(numerator, 10000)
            digits.append(remainder)
        assert value.denominator & (value.denominator - 1) == 0
        return {'numerator_base_10000': list(reversed(digits)), 'denominator_power_of_two': value.denominator.bit_length() - 1}
    return {'lower': encode(lower), 'upper': encode(upper), 'width_power_of_two': -bits}


def main():
    root_cases = 0
    for power in range(1, 9):
        values = list(range(4097))
        for base in [1, 2, 3, 10, 137, 10 ** 20 + 17]:
            values.extend([base ** power - 1, base ** power, base ** power + 1])
        for value in values:
            computed = root_newton(value, power)
            assert computed == root_binary(value, power)
            assert computed ** power <= value < (computed + 1) ** power
            for rule in ['floor', 'nearest', 'ceiling']:
                rounded_root(value, power, rule)
            root_cases += 1

    projection_cases = 0
    for family, minimum in [('A', 2), ('B', 4)]:
        for memory in range(minimum, 65):
            coefficients = [1] * memory
            if family == 'B':
                coefficients[0] = -1
            weights_numerators = []
            for index in range(memory):
                numerator = coefficients[:index + 1]
                weights_numerators.append(numerator)
                if index:
                    assert numerator == weights_numerators[index - 1] + [coefficients[index]]
            polynomial_coefficients = [-value for value in coefficients] + [1]
            numerator_sum = [(memory - index) * coefficients[index] for index in range(memory)] + [0]
            derivative_times_variable = [0] + [index * polynomial_coefficients[index] for index in range(1, memory + 1)]
            assert [numerator_sum[index] - derivative_times_variable[index] for index in range(memory + 1)] == [-memory * value for value in polynomial_coefficients]
            assert [*weights_numerators[-1], -1] == [-value for value in polynomial_coefficients]
            projection_cases += 1

    classification_cases = 0
    outcomes = {'constant': 0, 'escape': 0}
    for family, minimum in [('A', 2), ('B', 4)]:
        for memory in range(minimum, 7):
            for seed in combinations_with_replacement(range(5), memory):
                for power in range(1, 7):
                    for rule in ['floor', 'nearest', 'ceiling']:
                        outcome, steps, threshold = classify(seed, family, power, rule)
                        values = orbit(seed, family, power, rule, memory + steps + 2 * memory)
                        if family == 'A':
                            assert (outcome == 'constant') == (seed[-1] <= threshold)
                        if outcome == 'constant':
                            assert len(set(values[-2 * memory:])) == 1
                        else:
                            assert values[memory + steps - 1] > threshold
                        outcomes[outcome] += 1
                        classification_cases += 1

    prefixes = {
        'A063827': ('A', [1, 2], [1, 2, 2, 3, 4, 5, 6, 8, 10, 13, 16, 21, 26, 33, 42]),
        'A400644': ('A', [0, 0, 1], [0, 0, 1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 12, 17, 23]),
        'A400645': ('B', [0, 0, 0, 1], [0, 0, 0, 1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 12, 16]),
    }
    source_checks = {}
    for name, (family, seed, expected) in prefixes.items():
        values = orbit(seed, family, 2, 'nearest', 512)
        assert values[:len(expected)] == expected, (name, values[:len(expected)])
        source_checks[name] = {'prefix': expected, 'terms': len(values), 'decimal_sequence_sha256': hashlib.sha256(','.join(map(str, values)).encode()).hexdigest()}
    for name, (family, seed, expected) in prefixes.items():
        values = orbit(seed, family, 2, 'floor', 40)
        height = 2 if name == 'A063827' else 1
        assert values[-10:] == [height] * 10
        assert classify(seed, family, 2, 'ceiling')[0] == 'escape'

    assert orbit([2, 2, 2, 2], 'B', 2, 'floor', 40) == [2] * 40
    assert append_term([0, 2, 2, 2], 'B', 2, 'floor')[-1] == 3
    linear = [1, 2, 3]
    for unused in range(80):
        linear.append(linear[-1] + linear[-2] - linear[-3])
    assert linear == list(range(1, len(linear) + 1))
    assert (3 * 1 ** 2 - 10 ** 2) == -97
    critical_cases = 0
    for seed in combinations_with_replacement(range(6), 3):
        for power in range(1, 7):
            for rule in ['floor', 'nearest', 'ceiling']:
                values = orbit(seed, 'B', power, rule, 128)
                increments = [right - left for left, right in zip(values, values[1:])]
                assert all(0 <= later <= earlier for earlier, later in zip(increments, increments[2:]))
                if power >= 2 and rule == 'floor':
                    assert increments[-2:] == [0, 0]
                if rule == 'ceiling':
                    assert (sum(increments[-2:]) > 0) == (len(set(seed)) > 1)
                if power == 1:
                    assert increments == [increments[index % 2] for index in range(len(increments))]
                critical_cases += 1
    assert orbit([1, 1, 2], 'B', 2, 'nearest', 512) == [1 + index // 2 for index in range(512)]
    assert orbit([0, 0, 1], 'B', 2, 'nearest', 128)[-10:] == [1] * 10

    relatives = {}
    for name, rule, seed, expected in [
        ('A114833', 'ceiling', [0, 1], [0, 1, 2, 4, 8, 15, 28, 51, 93, 168, 304, 550, 995, 1799, 3253]),
        ('A114834', 'floor', [1, 2], [1, 2, 3, 5, 9, 16, 28, 50, 90, 162, 293, 529, 956, 1728, 3124]),
    ]:
        values = list(seed)
        while len(values) < 512:
            radicand_twice = values[-1] ** 2 + values[-2] ** 2
            result = root_newton(radicand_twice // 2, 2)
            assert 2 * result ** 2 <= radicand_twice < 2 * (result + 1) ** 2
            if rule == 'ceiling' and 2 * result ** 2 != radicand_twice:
                result += 1
            values.append(values[-1] + result)
        assert values[:len(expected)] == expected
        relatives[name] = {'prefix': expected, 'terms': 512, 'decimal_sequence_sha256': hashlib.sha256(','.join(map(str, values)).encode()).hexdigest()}

    result = {
        'status': 'pass',
        'integer_root_comparisons': root_cases,
        'integer_root_powers': [1, 8],
        'projection_identity_cases': projection_cases,
        'projection_memory_ranges': {'A': [2, 64], 'B': [4, 64]},
        'escape_classification_cases': classification_cases,
        'escape_classification_domain': {'A_memory': [2, 6], 'B_memory': [4, 6], 'power': [1, 6], 'seed_entries': [0, 4], 'seeds': 'all nondecreasing tuples', 'rounding': ['floor', 'nearest', 'ceiling']},
        'escape_classification_outcomes': outcomes,
        'oeis_prefixes': source_checks,
        'rms_prefixes': relatives,
        'critical_memory_three_cases': critical_cases,
        'critical_memory_three_domain': {'seed_entries': [0, 5], 'seeds': 'all nondecreasing triples', 'power': [1, 6], 'rounding': ['floor', 'nearest', 'ceiling'], 'terms': 128},
        'square_root_rate_intervals': {name: rate_interval(memory, family, 2) for name, memory, family in [('A063827', 2, 'A'), ('A400644', 3, 'A'), ('A400645', 4, 'B')]},
        'low_memory_example': 'The signed memory-three power-one orbit from (1,2,3) equals n+1 through index 82.',
        'scope': 'Exact finite arithmetic checks; infinite asymptotic statements are established by the written proofs in the note.',
    }
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    arguments = parser.parse_args()
    text = json.dumps(result, indent=2, ensure_ascii=False) + '\n'
    if arguments.output:
        arguments.output.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
