# I guess the case det == 0 is never considered :-(
#
# from math import gcd
#
# def ext_gcd(a: int, b: int) -> tuple[int, int, int]:
#     if b == 0:
#         return a, 1, 0
#     d, x, y = ext_gcd(b, a % b)
#     return d, y, x - y * (a // b)
#
# print(ext_gcd(240, 46))


total_cost = 0
with open("input.txt") as file:
    for instance in file.read().split("\n\n"):
        button_a, button_b, target = instance.split("\n")

        dx_a, dy_a = map(int, button_a.replace("Button A: ", "").replace("X+", "").replace("Y+", "").split(", "))
        dx_b, dy_b = map(int, button_b.replace("Button B: ", "").replace("X+", "").replace("Y+", "").split(", "))
        x_t, y_t = map(int, target.replace("Prize: ", "").replace("X=", "").replace("Y=", "").split(", "))

        x_t += 10000000000000
        y_t += 10000000000000

        cost_a, cost_b = 3, 1
        det = dx_a * dy_b - dx_b * dy_a
        det_a = x_t * dy_b - y_t * dx_b
        det_b = y_t * dx_a - x_t * dy_a

        if det != 0 and det_a % det == 0 and det_b % det == 0:
            total_cost += (det_a // det) * cost_a + (det_b // det) * cost_b

print(total_cost)
