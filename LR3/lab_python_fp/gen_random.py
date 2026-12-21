from random import randint


def gen_random(count, begin, end):
    for _ in range(count):
        yield randint(begin, end)


if __name__ == "__main__":
    print(list(gen_random(5, 1, 3)))
