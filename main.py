"""Sum of positive divisors for up to 128 integers below 2^62.

Deterministic Miller-Rabin for 64-bit integers plus Brent's variant
of Pollard's rho; sigma is then built from the prime factorisation.
"""

import glob
import math
import os
import sys
from collections import Counter
from random import Random

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
# Deterministic witness set for n < 2^64.
WITNESSES = [2, 325, 9375, 28178, 450775, 9780504, 1795265022]
RNG = Random(20261219)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in WITNESSES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    while True:
        y = RNG.randrange(1, n)
        c = RNG.randrange(1, n)
        m = 256
        g = r = q = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = pollard_brent(n)
    factor(d, out)
    factor(n // d, out)


def sigma(n):
    if n == 1:
        return 1
    factors = []
    rest = n
    for p in SMALL_PRIMES:
        while rest % p == 0:
            factors.append(p)
            rest //= p
    if rest > 1:
        factor(rest, factors)
    total = 1
    for p, e in Counter(factors).items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    count = nums[0]
    values = nums[1:1 + count]
    return "\n".join(str(sigma(v)) for v in values) + "\n"


def main():
    inputs = sorted(glob.glob("/input/*.in"))
    if inputs:
        src = inputs[0]
        stem = os.path.splitext(os.path.basename(src))[0]
        with open(src, encoding="utf-8") as fh:
            answer = solve(fh.read())
        os.makedirs("/output", exist_ok=True)
        with open(f"/output/{stem}.out", "w", encoding="utf-8") as fh:
            fh.write(answer)
    else:
        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
