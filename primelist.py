def _is_prime(n: int) -> bool:
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


def prime_list(l: int, r: int) -> list:
    return [n for n in range(l, r + 1) if _is_prime(n)]
