import math


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x: int, y: int) -> int:
            return x * y // math.gcd(x, y)

        lcm_ab = lcm(a, b)
        lcm_bc = lcm(b, c)
        lcm_ac = lcm(a, c)
        lcm_abc = lcm(lcm_ab, c)

        def count_ugly(num: int) -> int:
            return (
                num // a
                + num // b
                + num // c
                - num // lcm_ab
                - num // lcm_bc
                - num // lcm_ac
                + num // lcm_abc
            )

        left, right = 1, 2 * 10**9
        while left < right:
            mid = left + (right - left) // 2
            if count_ugly(mid) >= n:
                right = mid
            else:
                left = mid + 1

        return left