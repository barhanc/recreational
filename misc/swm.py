from typing import Sequence
from collections import Counter


def is_prime(num: int) -> bool:
    if num < 2:
        return False
    return not any(num % div == 0 for div in range(2, int(num**0.5) + 1))


def filter_prime_count(A: Sequence[int], B: Sequence[int]) -> list[int]:
    is_count_prime = {num: is_prime(count) for num, count in Counter(B).items()}
    return [num for num in A if not is_count_prime.get(num, False)]


# O(len(B)) for counter
# O(len(A)) for final list creation
# sum_i sqrt(c_i) where c_i is the count of i-th unique element of B (sum_i c_i = len(B))
# sum_i sqrt(c_i) <= sqrt((sum_i c_i) * (sum_i 1)) <= sqrt( len(B) * )
