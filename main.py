import time


def brute_force(n: int, s: int) -> int:
    count = 0
    limit = 1 << n
    for mask in range(limit):
        secured = 0
        for i in range(1, n + 1):
            bit_i = (mask >> (i - 1)) & 1
            if bit_i == 1:
                if i == 1:
                    secured += 1
                else:
                    bit_above = (mask >> (i - 2)) & 1
                    if bit_above == 1:
                        secured += 1
        if secured == s:
            count += 1
    return count


def dynamic_programming(n: int, s: int) -> int:
    # Edge cases
    if n == 0:
        return 1 if s == 0 else 0
    if s < 0 or s > n:
        return 0

    dp = [[[0] * 2 for _ in range(s + 1)] for _ in range(n + 1)]
    dp[1][0][0] = 1
    if s >= 1:
        dp[1][1][1] = 1

    for i in range(1, n):
        for j in range(s + 1):
            # Append 0: secured count stays the same
            dp[i + 1][j][0] += dp[i][j][0] + dp[i][j][1]

            # Append 1 after 0: no new secured pair
            dp[i + 1][j][1] += dp[i][j][0]

            # Append 1 after 1: new secured pair
            if j + 1 <= s:
                dp[i + 1][j + 1][1] += dp[i][j][1]

    return dp[n][s][0] + dp[n][s][1]


def option_one():
    try:
        n = int(input("Enter n: ").strip())
        s = int(input("Enter s: ").strip())
    except ValueError:
        print("Invalid input. Please enter integers.")
        return

    # Brute Force
    start = time.perf_counter()
    res_bf = brute_force(n, s)
    time_bf = (time.perf_counter() - start) * 1000

    # Dynamic Programming
    start = time.perf_counter()
    res_dp = dynamic_programming(n, s)
    time_dp = (time.perf_counter() - start) * 1000

    print(f"\nn={n}, s={s}")
    print(f"Brute Force: {res_bf}  |  Time: {time_bf:.3f} ms")
    print(f"DP:          {res_dp}  |  Time: {time_dp:.3f} ms\n")


def option_two():
    input_file = "inputs.txt"
    output_file = "output.txt"

    try:
        with open(input_file, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: '{input_file}' not found.")
        return

    results = []
    processed = 0

    for line in lines:
        line = line.strip()
        if not line:
            continue

        parts = line.split()
        if len(parts) < 2:
            print(f"Skipping invalid line: '{line}'")
            continue

        try:
            n = int(parts[0])
            s = int(parts[1])

            start = time.perf_counter()
            res = dynamic_programming(n, s)
            elapsed = (time.perf_counter() - start) * 1000

            results.append(f"n={n}, s={s} | DP: {res} | Time: {elapsed:.3f} ms")
            processed += 1

        except ValueError:
            print(f"Skipping invalid line: '{line}'")

    with open(output_file, "w") as f:
        f.write("\n".join(results))
        if results:
            f.write("\n")

    print(f"Processed {processed} combination(s).")
    print(f"Results saved to '{output_file}'.")


def main():
    print("Choose an option:")
    print("1. Input one combination (Brute Force + DP)")
    print("2. Read inputs.txt (DP only) -> output.txt")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        option_one()
    elif choice == "2":
        option_two()
    else:
        print("Invalid choice.")


if __name__ == "__main__":
    main()