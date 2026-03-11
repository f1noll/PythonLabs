from typing import List, Tuple


def guess_number(nums: List[int], target: int) -> Tuple[int, int]:
    """
    Угадывает число методом линейного перебора.

    Args:
        nums: Список чисел, в котором выполняется поиск.
        target: Искомое число.

    Returns:
        Кортеж из найденного числа и количества сравнений.

    Raises:
        ValueError: Если число отсутствует в списке.
    """
    count = 0

    for num in nums:
        count += 1
        if num == target:
            return target, count

    raise ValueError("Искомое число отсутствует в списке.")


def get_input_data() -> Tuple[int, List[int]]:
    """
    Получает данные с клавиатуры и формирует список диапазона.

    Returns:
        Кортеж из искомого числа и списка диапазона.

    Raises:
        ValueError: Если начало диапазона больше конца
        или если число не принадлежит диапазону.
    """
    start = int(input("Начало диапазона: "))
    end = int(input("Конец диапазона: "))
    target = int(input("Ваше число: "))

    if start > end:
        raise ValueError("Начало диапазона не может быть больше конца.")

    numbers = list(range(start, end + 1))

    if target not in numbers:
        raise ValueError("Число должно принадлежать заданному диапазону.")

    return target, numbers


if __name__ == "__main__":
    target, nums = get_input_data()
    result = guess_number(nums, target)

    print("Ваше число:", result[0])
    print("Количество сравнений:", result[1])