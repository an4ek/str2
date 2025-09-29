import timeit
import functools
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt


def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


def lucas(n):
    if n == 0:
        return 2
    elif n == 1:
        return 1
    else:
        return lucas(n - 1) + lucas(n - 2)


def fib_with_lucas(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    i = n // 2
    j = n - i
    Fi = fib_with_lucas(i)
    Fj = fib_with_lucas(j)
    Li = lucas_with_fib(i)
    Lj = lucas_with_fib(j)

    return (Fi * Lj + Fj * Li) // 2


def lucas_with_fib(n):
    if n == 0:
        return 2
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n + 1)


def measure_performance():
    n = 35
    n_values = list(range(5, n + 1, 2))

    fib_times = []
    luc_times = []
    fib_with_lucas_times = []
    lucas_with_fib_times = []

    print("=" * 100)
    print(
        f"{'n':^3} | {'F(n)':^8} | {'Fibonacci Time':^14} | {'Fib+Lucas Time':^14} | {'L(n)':^8} | {'Lucas Time':^12} | {'Lucas+Fib Time':^14}")
    print("=" * 100)

    for n in n_values:
        fib_time = timeit.timeit(functools.partial(fibonacci, n), number=1)
        fib_with_lucas_time = timeit.timeit(functools.partial(fib_with_lucas, n), number=1)
        luc_time = timeit.timeit(functools.partial(lucas, n), number=1)
        lucas_with_fib_time = timeit.timeit(functools.partial(lucas_with_fib, n), number=1)

        fib_times.append(fib_time)
        fib_with_lucas_times.append(fib_with_lucas_time)
        luc_times.append(luc_time)
        lucas_with_fib_times.append(lucas_with_fib_time)

        fib_result = fibonacci(n)
        fib_with_lucas_result = fib_with_lucas(n)
        luc_result = lucas(n)
        lucas_with_fib_result = lucas_with_fib(n)

        # Вывод в виде таблицы
        print(f"{n:^3} | {fib_result:^8} | {fib_time:^14.6f} | {fib_with_lucas_time:^14.6f} | "
              f"{luc_result:^8} | {luc_time:^12.6f} | {lucas_with_fib_time:^14.6f}")

        if fib_result != fib_with_lucas_result:
            print(f"! ОШИБКА: Fibonacci({n}) = {fib_result}, но fib_with_lucas({n}) = {fib_with_lucas_result}")

        if luc_result != lucas_with_fib_result:
            print(f"! ОШИБКА: Lucas({n}) = {luc_result}, но lucas_with_fib({n}) = {lucas_with_fib_result}")

    print("=" * 100)

    plt.figure(figsize=(12, 6))
    plt.plot(n_values, fib_times, 'bo-', label='Стандартный Фибоначчи', linewidth=2)
    plt.plot(n_values, fib_with_lucas_times, 'ro-', label='Фибоначчи через Люка', linewidth=2)
    plt.xlabel('n')
    plt.ylabel('Время выполнения (секунды)')
    plt.title('Сравнение производительности алгоритмов Фибоначчи')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()


measure_performance()