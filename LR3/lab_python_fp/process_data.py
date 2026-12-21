import argparse
import json
import re
from pathlib import Path

if __package__:
    from .cm_timer import cm_timer_1
    from .field import field
    from .gen_random import gen_random
    from .print_result import print_result
    from .unique import Unique
else:
    from cm_timer import cm_timer_1
    from field import field
    from gen_random import gen_random
    from print_result import print_result
    from unique import Unique


@print_result
def f1(data):
    return sorted(Unique(field(data, "job-name"), ignore_case=True), key=str.casefold)


@print_result
def f2(names):
    return list(filter(lambda s: re.match(r"^программист\b", s, re.IGNORECASE), names))


@print_result
def f3(names):
    return list(map(lambda s: f"{s} с опытом Python", names))


@print_result
def f4(names):
    salaries = gen_random(len(names), 100000, 200000)
    return [f"{name}, зарплата {salary} руб." for name, salary in zip(names, salaries)]


def main():
    parser = argparse.ArgumentParser(description="Обработка списка вакансий")
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    with args.path.open(encoding="utf-8-sig") as source:
        data = json.load(source)
    with cm_timer_1():
        f4(f3(f2(f1(data))))


if __name__ == "__main__":
    main()
