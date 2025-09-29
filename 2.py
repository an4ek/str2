def tribonacci(n):
    # Базовые случаи
    if n == 0 or n == 1:
        return 0
    elif n == 2:
        return 1

    # Рекурсивный случай
    return tribonacci(n - 1) + tribonacci(n - 2) + tribonacci(n - 3)


if __name__ == "__main__":
    print("Первые 15 чисел Трибоначчи:")
    for i in range(15):
        print(f"tribonacci({i}) = {tribonacci(i)}")

    print(f"\ntribonacci(5) = {tribonacci(5)}")  # Должно быть 4
    print(f"tribonacci(8) = {tribonacci(8)}")  # Должно быть 24