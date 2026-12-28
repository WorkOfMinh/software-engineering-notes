def f(a, b, c):
    if a > 0:
        if b > 0:
            x = a * b
            if c == 1:
                x = x - x * 0.1
            elif c == 2:
                x = x - x * 0.2
            return x
    return 0
