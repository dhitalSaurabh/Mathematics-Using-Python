def hill_climb(f, x):
    while True:
        best = max([x - 1, x + 1], key=f)
        if f(best) <= f(x):
            return x
        x = best

print(hill_climb(lambda x: -x*x + 8*x, 0))  # 4