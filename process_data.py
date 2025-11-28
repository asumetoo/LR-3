import json
import os
import sys

# Добавляем путь к текущей папке для импортов
sys.path.append(os.path.dirname(__file__))

from cm_timer import cm_timer_1
from print_result import print_result
from gen_random import gen_random
from unique import Unique

# Путь к файлу данных
path = os.path.join(os.path.dirname(__file__), 'data.json')

# Если файла нет - создаем его
if not os.path.exists(path):
    test_data = [
        {"job-name": "Программист"},
        {"job-name": "программист Python"},
        {"job-name": "Аналитик"},
        {"job-name": "ПРОГРАММИСТ Java"},
        {"job-name": "Дизайнер"},
        {"job-name": "Программист C++"}
    ]
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(test_data, f, ensure_ascii=False, indent=2)
    print(f"Создан файл {path}")

print(f"Используется файл: {path}")

with open(path, encoding='utf-8') as f:
    data = json.load(f)

@print_result
def f1(arg):
    return sorted(Unique([x["job-name"] for x in arg], ignore_case=True), key=str.lower)

@print_result
def f2(arg):
    return list(filter(lambda x: x.lower().startswith("программист"), arg))

@print_result
def f3(arg):
    return list(map(lambda x: x + " с опытом Python", arg))

@print_result
def f4(arg):
    salaries = list(gen_random(len(arg), 100000, 200000))
    return [f"{job}, зарплата {sal} руб." for job, sal in zip(arg, salaries)]

if __name__ == '__main__':
    print("Запуск обработки данных...")
    with cm_timer_1():
        result = f4(f3(f2(f1(data))))
    print("\nРезультат:")
    for item in result:
        print(item)