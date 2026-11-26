# для поиска НОДа
def nod(a, b):
    while b:
        a, b = b, a % b
    return a


class Frac:
    def __init__(self, ch, zn=1):
        if zn == 0: raise ZeroDivisionError("КАЗАХСТАН УГРОЖАЕТ НАМ БОМБАРДИРОВКОЙ")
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

def print_matrix(matrix, b): # вывод расширенной матрицы
    ls = [max(len(str(matrix[l][c])) for l in range(len(matrix))) for c in range(len(matrix))]
    l  = max(len(str(b[l])) for l in range(len(matrix)))
    for i in range(len(matrix)):
        for x in range(len(matrix)):
            print(" " * (ls[x] - len(str(matrix[i][x]))) + str(matrix[i][x]), end=" ")
        print("| " + " " * (l - len(str(b[i]))) + str(b[i]))

def forward(matrix, b, n):
    row = 0
    for col in range(n):
        p = None
        for i in range(row, n):
            if matrix[i][col] != 0:
                p = i
                break
        if p is None:
            continue
        if p != row:
            print(f"\nПоменяем местами строки {row + 1} и {p + 1}:")
            matrix[row], matrix[p] = matrix[p], matrix[row]
            b[row], b[p] = b[p], b[row]
            print_matrix(matrix, b)
        for r in range(row + 1, n):
            delta = matrix[r][col] / matrix[row][col]
            if delta != 0:
                for j in range(col, n):
                    matrix[r][j] -= delta * matrix[row][j]
                b[r] -= delta * b[row]
                m = f", умноженную на {abs(delta)}," if abs(delta) != 1 else ""
                if delta > 0:
                    print(f"\nВычтем {row + 1} строку{m} из {r + 1} строки:")
                else:
                    print(f"\nПрибавим {row + 1} строку{m} к {r + 1} строке:")
                print_matrix(matrix, b)
        row += 1
    return row

def equation(matrix, b, r):
    s = ""
    for i in range(r, len(matrix)):
        u, k, x, index = "*", matrix[r][i], "x", f"{i + 1}"
        if matrix[r][i] != 0:
            if i == r:
                sign = ""
                if matrix[r][i] == 1:
                    k, u = "", ""
                elif matrix[r][i] == -1:
                    k, u = "", "-"
            elif matrix[r][i] > 0:
                sign = " + "
                if matrix[r][i] == 1:
                    k, u = "", ""
            else:
                sign, k = " - ", abs(k)
                if matrix[r][i] == -1: k, u = "", ""
        else:
            sign, k, u, x, index = "", "", "", "", ""
        if u == "*" and matrix[r][i].zn != 1:
            k = f"({k})"
        s += f"{sign}{k}{u}{x}{index}"
    return s + f" = {b[r]}"

def chek(row, n, b):
    for i in range(row, n):
        if b[i] != 0:
            print(f"Ответ: система не имеет решений, т. к. rgA = {row}, что меньше rgÃ = {row + 1}")
            return False
    if row < n:
        print(f"Ответ: система имеет бесконечно много решений, т. к. rgA = rgÃ = {row}, что меньше количества неизвестных: {n}")
        return False
    return True

def back_move(matrix, b):
    ans = [Frac(0) * i for i in range(len(matrix))]
    b = b.copy()
    for r in range(len(matrix) - 1, -1, -1):
        print(f"из уравнения: {equation(matrix, b, r)} получаем:", end=" ")
        for c in range(r + 1, len(matrix)):
            b[r] = b[r] - matrix[r][c] * ans[c]
        ans[r] = b[r] / matrix[r][r]
        print(f"x{r + 1} = {ans[r]}")
    return ans

def solve(matrix, b):
    print("**Решение**")
    matrix = [row.copy() for row in matrix]
    b = b.copy()
    n = len(matrix)

    print("Запишем расширенную матрицу: ")
    print_matrix(matrix, b)

    row = forward(matrix, b, n)
    if not chek(row, n, b):
        return

    print("\nПолучили матрицу треугольного вида, теперь считаем неизвестные:")
    ans = back_move(matrix, b)

    print("\nОтвет:", end=" ")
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
        except (ValueError, ZeroDivisionError):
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