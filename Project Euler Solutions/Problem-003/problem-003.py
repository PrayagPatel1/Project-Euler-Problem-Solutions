def problem3_solution() -> None:
    problem_target = 600851475143

    target = problem_target

    prime_factors = []

    while target % 2 == 0:
        prime_factors.append(2)
        target //= 2

    odd = 3
    while odd * odd <= target:
        if target % odd == 0:
            prime_factors.append(odd)
            target //= odd
        odd += 2

    if target > 2:
        prime_factors.append(target)

    print(f"Largest Prime Factor of {problem_target}: {prime_factors[-1]}")

if __name__ == '__main__':
    problem3_solution()