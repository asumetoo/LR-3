from field import field
from gen_random import gen_random
from unique import Unique
from print_result import test_1, test_2, test_3, test_4
from cm_timer import cm_timer_1, cm_timer_2
from time import sleep


def main():
    print("=== Демонстрация работы всех генераторов ===")

    print("\n1. Генератор field:")
    goods = [
        {'title': 'Ковер', 'price': 2000, 'color': 'green'},
        {'title': 'Диван', 'color': 'black'}
    ]
    print("field(goods, 'title'):", list(field(goods, 'title')))
    print("field(goods, 'title', 'price'):", list(field(goods, 'title', 'price')))

    print("\n2. Генератор gen_random:")
    print("gen_random(5, 1, 3):", list(gen_random(5, 1, 3)))

    print("\n3. Генератор Unique:")
    data = ['a', 'A', 'b', 'B', 'a']
    print("Unique(data):", list(Unique(data)))
    print("Unique(data, ignore_case=True):", list(Unique(data, ignore_case=True)))

    print("\n4. Сортировка по модулю:")
    # Переносим код сортировки прямо сюда
    data = [4, -30, 30, 100, -100, 123, 1, 0, -1, -4]
    result = sorted(data, key=abs, reverse=True)
    print("С sorted + abs:", result)
    result_with_lambda = sorted(data, key=lambda x: abs(x), reverse=True)
    print("С lambda:", result_with_lambda)

    print("\n5. Декоратор print_result:")
    test_1()
    test_2()
    test_3()
    test_4()

    print("\n6. Контекстные менеджеры для замера времени:")
    with cm_timer_1():
        sleep(0.5)
    with cm_timer_2():
        sleep(0.5)

    print("\n7. Для запуска финальной задачи выполните в терминале:")
    print("   python lab_python_fp/process_data.py data.json")


if __name__ == '__main__':
    main()