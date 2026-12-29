x = [1, 2, 3, 4, 5]
new1 = list(map(lambda x: x * 10, x))
print(new1)


new2 = list(filter(lambda x: x > 10 and x % 5 == 0, x))
print(new2)


def get_user() -> tuple[str, int]:
    return "Daniel", 25


name, age = get_user()


def test_mapping():
    l = [1, 2, 3, 4, 5, 6]
    return list(map(lambda x: x + 1, l))


def test_filter():
    l = [1, 2, 3, 4, 5, 6]
    return list(filter(lambda x: x % 2 == 0, l))


print(test_filter())
print(test_mapping())
