# для поиска НОДа
from asyncio.windows_events import NULL


def nod(a, b):
    while b:
        a, b = b, a % b
    return a


class Frac:
    def __init__(self, ch, zn=1):
        if zn == 0: raise "КАЗАХСТАН УГРОЖАЕТ НАМ БОМБАРДИРОВКОЙ"
        if zn < 0: ch, zn = -ch, -zn
        g = nod(abs(ch), zn)
        self.ch = ch // g  # делим на нод
        self.zn = zn // g

    @staticmethod
    def _wrap(x): # проверяем является ли x уже объектом класса Frac
        return x if isinstance(x, Frac) else Frac(x)

    # меняем операции в магических методах на свои для дробей
    def __add__(self, o):
        o = Frac._wrap(o)
        return Frac(self.ch * o.zn + o.ch * self.zn, self.zn * o.zn)

    def __sub__(self, o):
        o = Frac._wrap(o)
        return Frac(self.ch * o.zn - o.ch * self.zn, self.zn * o.zn)

    def __mul__(self, o):
        o = Frac._wrap(o)
        return Frac(self.ch * o.ch, self.zn * o.zn)

    def __truediv__(self, o):
        o = Frac._wrap(o)
        return Frac(self.ch * o.zn, self.zn * o.ch)

    def __eq__(self, o):
        o = Frac._wrap(o)
        return self.ch == o.ch and self.zn == o.zn

    def __str__(self):
        return str(self.ch) if self.zn == 1 else f"{self.ch}/{self.zn}"

    def __abs__(self):
        return Frac(abs(self.ch), self.zn)

    def __lt__(self, o):
        o = Frac._wrap(o)
        return self.ch * o.zn < o.ch * self.zn

    def __gt__(self, o):
        o = Frac._wrap(o)
        return self.ch * o.zn > o.ch * self.zn

def parse_frac(s):
    if "/" in s:
        ch, zn = s.split("/")
        return Frac(int(ch), int(zn))
    if "." in s:
        whole, part = s.split(".")
        return Frac(int(whole + part), 10 ** len(part))
    return Frac(int(s))

def print_matrix(matrix, b):
    ls = [max(len(str(matrix[l][c])) for l in range(len(matrix))) for c in range(len(matrix))]
    l  = max(len(str(b[l])) for l in range(len(matrix)))
    for i in range(len(matrix)):
        for x in range(len(matrix)):
            print(" " * (ls[x] - len(str(matrix[i][x]))) + str(matrix[i][x]), end=" ")
        print("| " + " " * (l - len(str(b[i]))) + str(b[i]))

def solve(matrix, b):
    print("**Решение**")
    matrix = [row.copy() for row in matrix]
    b = b.copy()
    ans = [0*i for i in range(len(matrix))]

    print("Запишем расширенную матрицу: ")
    print_matrix(matrix, b)
    for k in range(1, len(matrix)):
        for r in range(k, len(matrix)):
            if matrix[k - 1][k - 1] == 0:
                for k2 in range(k, len(matrix)):
                    if matrix[k2][k - 1] != 0:
                        print(f"Поменяем местами строки {k} и {k2 + 1}:")
                        for r2 in range(len(matrix)):
                            matrix[k-1][r2], matrix[k2][r2] = matrix[k2][r2], matrix[k-1][r2]
                        b[k - 1], b[k2] = b[k2], b[k - 1]
                        print_matrix(matrix, b)
                        break
            if matrix[k - 1][k - 1] == 0:
                return print(f"Ответ: Cистема не имеет решений")
            delta = matrix[r][k - 1] / matrix[k - 1][k - 1]

            for j in range(k - 1, len(matrix)):
                matrix[r][j] -= delta * matrix[k - 1][j]
            b[r] -= delta * b[k - 1]
            if delta != 0:
                if delta != 1:
                    print(f"Вычтем из {r + 1} строки {k} строку, умноженную на {delta}:")
                else:
                    print(f"Вычтем из {r + 1} строки {k} строку:")
                print_matrix(matrix, b)

    for i in range(len(matrix) - 1, -1, -1): # проверка на количество решений СЛАУ
        if matrix[i][i] == 0:
            if b[i] == 0:
                return print("Ответ: Система имеет бесконечное количество решений 1")
            else: return print("Ответ: Cистема не имеет решений 1")

    print("Получили матрицу треугольного вида, теперь считаем неизвестные:")
    for r in range(len(matrix) - 1, -1, -1):
        for i in range(r, len(matrix)):
            u, e, k, x, index = "*", "", matrix[r][i], "x", f"{i + 1}"
            if matrix[r][i] != 0:
                if i == r:
                    sign = ""
                    if matrix[r][i] == 1 or matrix[r][i] == -1: k, u = "", ""
                    # print(f"{matrix[r][i]}*x{i + 1}", end="" if i != len(matrix) - 1 else f" = {b[r]}\n")
                    # print(f" - {abs(matrix[r][i])}*x{i + 1}", end="" if i != len(matrix) - 1 else f" = {b[r]}\n")
                    # print(f" + {matrix[r][i]}*x{i + 1}", end="" if i != len(matrix) - 1 else f" = {b[r]}\n")
                elif matrix[r][i] > 0:
                    sign = " + "
                    if matrix[r][i] == 1:
                        k, u = "", ""
                else:
                    sign, k = " - ", abs(k)
                    if matrix[r][i] == -1: k, u = "", ""
            else: sign, k, u, x, index = "", "", "", "", ""
            if i == len(matrix) - 1: e = f" = {b[r]}\n"
            print(f"{sign}{k}{u}{x}{index}", end = e)
        for c in range(r + 1, len(matrix)):
            b[r] = b[r] - matrix[r][c] * ans[c]

        ans[r] = b[r] / matrix[r][r]

    print("Ответ:", end=" ")
    for i in range(len(matrix)):
        print(f"x{i + 1} = {ans[i]}", end=", " if i!= len(matrix) - 1 else "")
    return ans

def read_int(s):
    while True:
        try:
            value = int(input(s))
        except ValueError:
            print("Введите целое число")
            continue
        if value < 1:
            print("Введите положительное число")
        else:
            return value

def read_numbers(s, n):
    while True:
        try:
            numbers = [parse_frac(x) for x in input(s).split()]
        except ValueError:
            print("Вводите числа")
            continue
        if len(numbers) != n:
            print(f"Ошибка: Введите {n} свободных члена")
        else:
            return numbers

def main():
    n = read_int("Введите количество неизвестных: ")
    a = [read_numbers(f"Введите коэфициенты {i + 1} уравнения: ", n) for i in range(n)]
    b = read_numbers("Введите правую часть уравнений: ", n)

    solve(a, b)
if __name__ == '__main__':
    main()

"""
3
0 1 1
0 0 2
1 -1 2
3 1 2
"""

"""
3
0 0 2
0 1 1
1 1 2
3 2 1
"""

"""
3
0 1 1
1 1 2
0 0 2
2 1 3
"""

"""
3
17 23 -4
25 9 7
3 89 706
13 11 -1
"""
# Ответ: x1 = 27057/79208, x2 = 24201/79208, x3 = -1639/39604
"""
3
5 4 1
0 3 -2
0 0 1
3 4 1
"""
# Ответ: x1 = -1.2, x2 = 2, x3 = 1

"""
2
1 1
1 -1
3 1
"""
# Ответ: x1 = 2, x2 = 1

"""
2
0 1
1 0
2 3
"""
# Ответ: x1 = 3, x2 = 2 (нужна перестановка строк)

"""
3
0 2 1
1 1 1
2 0 3
4 3 2
"""
# Ответ: x1 = 1, x2 = 2, x3 = 0

"""
2
0.5 1
2 -1
2 0
"""
# Ответ: x1 = 0.8, x2 = 1.6

"""
1
4
8
"""
# Ответ: x1 = 2

"""
2
1 1
2 2
1 3
"""
# Ответ: решений нет (после прямого хода 0 = 1)

"""
2
1 1
2 2
1 2
"""
# Ответ: бесконечно много решений (после прямого хода 0 = 0)

"""
3
1 2 3
2 4 6
0 0 1
1 3 5
"""
# Ответ: решений нет (вторая строка даёт x + 2y + 3z = 1.5, первая даёт 1)

"""
3
1 1 1
0 1 1
1 2 2
3 2 5
"""
# Ответ: бесконечно много решений (x = 1, y + z = 2, одна переменная свободна)

"""
4
1 1 1 1
1 1 -1 -1
1 -1 1 1
1 -1 -1 1
1 2 1 1
"""
# Ответ: x1 = 1.5, x2 = 0, x3 = 0, x4 = -0.5

"""
5
0 2 1 0 1
1 1 0 2 0
2 0 3 1 1
1 -1 1 0 2
0 1 1 3 -1
12 11 20 12 12
"""
# Ответ: x1 = 1, x2 = 2, x3 = 3, x4 = 4, x5 = 5