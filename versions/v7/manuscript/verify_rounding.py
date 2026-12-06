import json
from fractions import Fraction
from itertools import combinations_with_replacement
from math import isqrt


def orbit(seed, signed_rule, rule, count):
    values = list(seed)
    while len(values) < count:
        window = values[-len(seed):]
        radicand = sum(value * value for value in window)
        if signed_rule:
            radicand -= 2 * window[0] * window[0]
        assert radicand >= 0
        lower = isqrt(radicand)
        if rule == 'floor':
            following = lower
        elif rule == 'ceiling':
            following = lower + (radicand != lower * lower)
        else:
            following = lower + (radicand > lower * lower + lower)
        assert following >= values[-1]
        values.append(following)
    return values


def main():
    equilibrium = {}
    for dimension, signed_rule in [(2, False), (3, False), (4, True)]:
        key = 'signed' if signed_rule else f'norm-{dimension}'
        equilibrium[key] = {}
        for rule in ['floor', 'nearest', 'ceiling']:
            fixed = []
            for height in range(101):
                values = orbit([height] * dimension, signed_rule, rule, dimension + 1)
                if values[-1] == height:
                    fixed.append(height)
            expected = ([0, 1] if dimension == 3 else [0, 1, 2]) if rule == 'floor' else ([0] if dimension == 3 or rule == 'ceiling' else [0, 1])
            assert fixed == expected
            equilibrium[key][rule] = fixed
    floor_seeds = {}
    for identifier, seed, signed_rule in [('A063827', [1, 2], False), ('A400644', [0, 0, 1], False), ('A400645', [0, 0, 0, 1], True)]:
        values = orbit(seed, signed_rule, 'floor', 256)
        target = 2 if identifier == 'A063827' else 1
        assert all(value == target for value in values[len(seed):])
        floor_seeds[identifier] = {'constant_after_seed': target}
    signed_seed = orbit([0, 0, 0, 1], True, 'nearest', 28)
    assert signed_seed[25] == 324 and signed_seed[27] == 558
    lower = Fraction(17, 10)
    growth = Fraction(5, 3)
    assert lower - growth == Fraction(1, 30)
    assert Fraction(7, 17) * 583**2 - 240 * 583 == Fraction(583, 17) > 0
    assert Fraction(7, 17) * 582**2 - 240 * 582 < 0
    older_sources = {}
    for identifier, seed, rule, expected in [
        ('A104803', [1, 3], 'floor', [1,3,3,4,5,6,7,9,11,14,17,22,27,34,43,54,69]),
        ('A104805', [1, 3], 'ceiling', [1,3,4,5,7,9,12,15,20,25,33,42,54,69,88,112,143]),
        ('A104863', [10, 30], 'floor', [10,30,31,43,53,68,86,109,138,175,222,282,358,455,578,735,935]),
    ]:
        values = orbit(seed, False, rule, 64)
        assert values[:len(expected)] == expected
        older_sources[identifier] = {'source_terms_matched': len(expected)}
    values = orbit([10, 30], False, 'floor', 17)
    assert values[16] == 935 and values[14] + values[12] + 1 == 937
    classification_count = 0
    for dimension, signed_rule in [(2, False), (3, False), (4, True)]:
        for seed in combinations_with_replacement(range(6), dimension):
            for rule in ['floor', 'nearest', 'ceiling']:
                if rule == 'ceiling':
                    bounded = seed[-1] == 0
                elif signed_rule:
                    bounded = (seed[-1] <= 1 or len(set(seed)) == 1 and seed[-1] == 2) if rule == 'floor' else seed == (0, 0, 0, 0) or seed == (1, 1, 1, 1)
                else:
                    threshold = (2 if dimension == 2 else 1) if rule == 'floor' else (1 if dimension == 2 else 0)
                    bounded = seed[-1] <= threshold
                values = orbit(seed, signed_rule, rule, 64)
                if bounded:
                    assert len(set(values[-dimension:])) == 1
                    assert values[-1] == seed[-1]
                else:
                    threshold = (2 if dimension != 3 else 1) if rule == 'floor' else (1 if dimension != 3 else 0) if rule == 'nearest' else 0
                    assert values[-1] > threshold
                classification_count += 1
    python_parity = {}
    for identifier, seed, signed_rule in [('A063827', [1, 2], False), ('A400644', [0, 0, 1], False), ('A400645', [0, 0, 0, 1], True)]:
        values = orbit(seed, signed_rule, 'nearest', 2048)
        parity = [value % 2 for value in values]
        python_parity[identifier] = {'terms': len(values), 'odd_terms': sum(parity), 'last_term_bits': values[-1].bit_length(), 'equal_parity_pairs': {str(lag): sum(parity[position] == parity[position-lag] for position in range(lag, len(values))) for lag in range(1, 17)}}
    return {'status': 'ALL_CHECKS_OK', 'equilibria_through_100': equilibrium, 'floor_seed_orbits': floor_seeds, 'initial_data_classifications_checked': classification_count, 'signed_common_tail_seed': 583, 'signed_common_tail_margin': '583/17', 'older_source_examples': older_sources, 'A104863_exact_plus_one_counterexample': {'index': 17, 'actual': 935, 'conjectured': 937}, 'python_parity': python_parity}


if __name__ == '__main__':
    print(json.dumps(main(), indent=2, sort_keys=True))
