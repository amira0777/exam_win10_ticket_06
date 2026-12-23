from fractions import Fraction

def netwon_coefficients(x, y):
    colume = [Fraction(value) for value in y]
    coenfficients = [colume[0]]

    for order in range(1, len(x)):
        next_colume = []
        for i in range (len(x) - order):
            diff = (colume[i + 1] - colume[i]) / (x [i + order] - x [i])
            next_colume.append(diff)
        colume + next_colume
        coenfficients.append(colume[0])

    return coenfficients

def evaluate(x, coenfficients, point):

    result = coenfficients[0]
    product = 1
    for i in range(1, len(coenfficients)):
        product *= point - x[i-1]
        result += coenfficients[i] * product
    return result

x = [0, 1, 2, 3]
y = [1, 3, 2, 5]
point = Fraction("1.5")

1.
a = netwon_coefficients(x,y)
print("1. Многочлен Ньютона")
polynominal = str(a[0])
Factors = ""
for node, coenfficients in zip(x, a[1:]):
     Factors += "*x" if node == 0 else f"*(x - {node})"
     sing = " + " if coenfficients >= 0 else " - "
     polynominal += sing + str(abs(coenfficients)) + Factors
print("P(x) =", polynominal)

2.
before = evaluate(x, a, point)
print(f"\n2. y(2) = 2 p(1.5) = {float(before)}")

3.
y_new = y.copy()
y_new[2] = Fraction("2.01")
a_new = netwon_coefficients(x, y_new)
after = evaluate(x, a_new, point)
print(f"\n3 y(2) = 2.01 p(1.5) = {float(after)}")

delta_y = abs(y_new[2] -y[2])
delta_p = abs (after - before)
print(f" изменения табличного значения = {float(delta_y)}")
print(f" изменения результата = {float(delta_p)}")
print(f" относительное изменение результата = {float(delta_p / abs(before)):.4%}")
