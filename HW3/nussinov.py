
PAIRS = {
    ("A", "U"),
    ("U", "A"),
    ("G", "C"),
    ("C", "G"),
}


def nussinov(sequence):
    n = len(sequence)

    dp = [[0] * n for _ in range(n)]
    choice = [[None] * n for _ in range(n)]

    # Заполняем таблицу для отрезков возрастающей длины.
    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1

            # Вариант: первый нуклеотид не образует пару.
            best = dp[i + 1][j] if i + 1 < n else 0
            best_k = None

            # Пробуем соединить первый нуклеотид с k.
            # Между ними должно быть не менее трех нуклеотидов.
            for k in range(i + 4, j + 1):
                if (sequence[i], sequence[k]) not in PAIRS:
                    continue

                left = dp[i + 1][k - 1]
                right = dp[k + 1][j] if k + 1 < n else 0

                current = 1 + left + right

                if current > best:
                    best = current
                    best_k = k

            dp[i][j] = best
            choice[i][j] = best_k

    # Восстанавливаем найденные пары.
    result = []

    def traceback(i, j):
        if i >= j:
            return

        k = choice[i][j]

        if k is None:
            traceback(i + 1, j)
        else:
            result.append((i + 1, k + 1))

            traceback(i + 1, k - 1)
            traceback(k + 1, j)

    if n > 0:
        traceback(0, n - 1)

    return result


def main():
    sequence = input().strip().upper()

    if any(nucleotide not in "ACGU" for nucleotide in sequence):
        raise ValueError("Sequence must contain only A, C, G and U.")

    pairs = nussinov(sequence)

    output = []
    for i, j in pairs:
        output.extend([str(i), str(j)])

    print(" ".join(output))


if __name__ == "__main__":
    main()
