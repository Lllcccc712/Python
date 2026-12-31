import math
a = float(input("二次项系数"))
b = float(input("一次项系数"))
c = float(input("常数项系数"))
def quadratic_roots(a, b, c):
    delta = b ** 2 - 4 * a * c
    if delta < 0:
        print("无实数根")
    if delta > 0:
        x1 = (-b + delta ** 0.5) / (2 * a)
        x2 = (-b - delta ** 0.5) / (2 * a)
        return x1, x2
print(quadratic_roots(a, b, c))
#先写一个求根公式，函数什么的学了再补充注释

import math
a = float(input("二次项系数"))
b = float(input("一次项系数"))
c = float(input("常数项系数"))
def quadratic_roots(a, b, c):
    if a == 0:
        print("不是二次方程")
    else:
        delta = b ** 2 - 4 * a * c
        if delta < 0:
           print("无实数根")
           print(f"delta = {delta}")
        elif delta == 0:
            x = -b / 2 * a
            return x
        if delta > 0:
            x1 = (-b + delta ** 0.5) / (2 * a)
            x2 = (-b - delta ** 0.5) / (2 * a)
            print(f"delta = {delta}")
            return x1, x2

print(quadratic_roots(a, b, c))

#单个条件判断：if else
#多个条件判断：if elif elif elif ... else