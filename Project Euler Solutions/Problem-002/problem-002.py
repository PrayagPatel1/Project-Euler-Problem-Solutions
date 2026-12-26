def problem2_solution() -> None:
    prev0 = 0
    prev1 = 1
    even_sum = 0

    while (prev1 < 4000000):
        prev0, prev1 = prev1, prev1 + prev0

        if (prev1 % 2 == 0):
            even_sum += prev1

    print(f"Sum: {even_sum}")

if __name__ == '__main__':
    problem2_solution()
