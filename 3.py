def del_all_e(s, e):
    # Базовый случай: пустая строка
    if len(s) == 0:
        return ""

    # Рекурсивный случай
    if s[0] == e:
        return del_all_e(s[1:], e)
    else:
        return s[0] + del_all_e(s[1:], e)


if __name__ == "__main__":
    test_string = "мама мыла раму"
    char_to_remove = "а"

    result = del_all_e(test_string, char_to_remove)
    print(f"Исходная строка: '{test_string}'")
    print(f"Удаляем символ: '{char_to_remove}'")
    print(f"Результат: '{result}'")