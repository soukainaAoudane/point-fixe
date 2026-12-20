import math


def f1(x):
    return math.exp(-x) - x


def g1_1(x):
    return math.exp(-x)


def g1_2(x):
    if x <= 0:
        raise ValueError("g1_2 est definie uniquement pour x > 0")
    return -math.log(x)


def g1_3(x):
    return x + 0.5 * f1(x)


def f2(x):
    return x**3 + x - 1


def g2_1(x):
    return 1 / (1 + x**2)


def g2_2(x):
    return math.copysign(abs(1 - x) ** (1 / 3), 1 - x)


def g2_3(x):
    return x - 0.5 * f2(x)


def f3(x):
    return math.cos(x) - x


def g3_1(x):
    return math.cos(x)


def g3_2(x):
    if not -1 <= x <= 1:
        raise ValueError("g3_2 est definie uniquement sur [-1, 1]")
    return math.acos(x)


def g3_3(x):
    return x + 0.5 * f3(x)
