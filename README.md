# Divisor Sum Sprint: Fastest Python

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/rieztu/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/rieztu/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Entry for the make.fun bounty
[Divisor Sum Sprint: Fastest Python](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3).

`main.py` is a dependency-free Python 3 program. It reads `N` (1–128)
followed by `N` integers `X` (2 ≤ X ≤ 4611686018427387903) from stdin and
prints, one per line, the sum of all positive divisors of each `X`.

Speed comes from factoring each `X` exactly:

- one primorial gcd strips all prime factors up to 97 at once;
- deterministic Miller–Rabin bases for 64-bit integers (via the C
  implementation of `pow(a, d, n)`) recognise primes immediately;
- perfect squares are split with `isqrt`;
- remaining hard composites fall to Brent's Pollard rho with batched
  gcd (128 steps per gcd);
- sigma is accumulated multiplicatively from prime exponents, and
  repeated inputs are cached.

## Run

```sh
printf '3\n360\n999999937\n1000000016000000063\n' | python3 main.py
```

Output:

```text
1170
999999938
1000000018000000080
```

## License

MIT — see [LICENSE](LICENSE).
