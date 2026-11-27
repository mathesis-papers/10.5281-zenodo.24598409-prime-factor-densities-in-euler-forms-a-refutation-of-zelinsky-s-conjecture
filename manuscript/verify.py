"""Compare two Euler-form enumerations through 10**6 using integer arithmetic."""

from array import array
from fractions import Fraction
from math import isqrt


LIMIT = 10**6
PAIRS = ((3, 0), (4, 0), (4, -3), (3, 5))


def factorization_counts(limit):
    least = array("I", range(limit + 1))
    for prime in range(2, isqrt(limit) + 1):
        if least[prime] == prime:
            for multiple in range(prime * prime, limit + 1, prime):
                if least[multiple] == multiple:
                    least[multiple] = prime

    members = {}
    for number in range(2, limit + 1):
        remainder = number
        total = distinct = special = 0
        while remainder > 1:
            prime = least[remainder]
            exponent = 0
            while remainder % prime == 0:
                remainder //= prime
                exponent += 1
            total += exponent
            distinct += 1
            if exponent % 2:
                if special or exponent % 4 != 1 or prime % 4 != 1:
                    break
                special = prime
        else:
            if special:
                members[number] = (total, distinct)
    return members


def trial_factor(square_factor):
    factors = {}
    divisor = 2
    while divisor * divisor <= square_factor:
        while square_factor % divisor == 0:
            square_factor //= divisor
            factors[divisor] = factors.get(divisor, 0) + 1
        divisor += 1
    if square_factor > 1:
        factors[square_factor] = 1
    return factors


def square_form_counts(limit):
    prime_flags = bytearray(b"\x01") * (limit + 1)
    prime_flags[0:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if prime_flags[prime]:
            start = prime * prime
            prime_flags[start::prime] = bytes(1 + (limit - start) // prime)

    members = {}
    for square_factor in range(1, isqrt(limit // 5) + 1):
        square = square_factor * square_factor
        factors = trial_factor(square_factor)
        total = 2 * sum(factors.values()) + 1
        for prime in range(5, 1 + limit // square, 4):
            if prime_flags[prime] and factors.get(prime, 0) % 2 == 0:
                number = prime * square
                if number in members:
                    raise ValueError(f"Nonunique representation: {number}")
                members[number] = (total, len(factors) + int(prime not in factors))
    return members


def check_intercept_thresholds():
    slopes = (-1, 3, 4)
    offsets = tuple(Fraction(index, 2) for index in range(-8, 41))
    exponent_limit = 10
    comparisons = 0
    for base in (2, 3):
        for part in range(1, 61):
            part_factors = trial_factor(part)
            if any(prime <= base for prime in part_factors):
                continue
            square_factors = [trial_factor(part * base**exponent)
                              for exponent in range(exponent_limit + 1)]
            for slope in slopes:
                part_score = 2 * sum(part_factors.values()) - slope * len(part_factors)
                for offset in offsets:
                    cutoff = -(-(offset + 2 * slope - 1 - part_score) // 2)
                    direct = [2 * sum(factors.values()) + 1 >= slope * (len(factors) + 1) + offset
                              for factors in square_factors]
                    formula = [part_score >= offset + slope - 1] + [
                        exponent >= max(1, cutoff) for exponent in range(1, exponent_limit + 1)]
                    if direct != formula:
                        raise ValueError((base, part, slope, offset, direct, formula))
                    comparisons += len(direct)
    print(f"Least-prime exponent thresholds agree in {comparisons:,} finite comparisons.")


def main():
    direct = factorization_counts(LIMIT)
    square = square_form_counts(LIMIT)
    if direct != square:
        raise ValueError("Euler-form membership or factor counts differ")
    if not (direct[5] == (1, 1) and direct[20] == (3, 2) and
            125 not in direct and direct[3125] == (5, 1) and
            direct[32805] == (9, 2)):
        raise ValueError("Euler-form boundary examples differ")
    print(f"Euler-form membership, Omega and omega agree for 1 <= n <= {LIMIT:,}.")
    print("Threshold              E       E(3,0)       E(4,0)      E(4,-3)       E(3,5)")
    for threshold in (10**3, 10**4, 10**5, LIMIT):
        factors = [pair for number, pair in direct.items() if number <= threshold]
        counts = [sum(total >= slope * distinct + intercept for total, distinct in factors)
                  for slope, intercept in PAIRS]
        print(f"{threshold:>9,} {len(factors):>14,}" + "".join(f"{count:>13,}" for count in counts))
    print("At n=5, (4,-3) holds and (3,0) fails.")
    check_intercept_thresholds()
    print("The limiting densities and intercept asymptotics are proved in Theorems 1 and 2.")


if __name__ == "__main__":
    main()
