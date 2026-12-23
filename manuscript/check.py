"""Check the polynomial certificates and finite recurrence ranges in the note."""

from itertools import zip_longest
from math import comb


def add(left, right):
    result = [a + b for a, b in zip_longest(left, right, fillvalue=0)]
    while result and result[-1] == 0:
        result.pop()
    return result


def product(*polynomials):
    result = [1]
    for poly in polynomials:
        if not result or not poly:
            return []
        coeffs = [0] * (len(result) + len(poly) - 1)
        for i, a in enumerate(result):
            for j, b in enumerate(poly):
                coeffs[i + j] += a * b
        result = add(coeffs, [])
    return result


def power(poly, exponent):
    return product(*([poly] * exponent))


def derivative(poly):
    return [i * value for i, value in enumerate(poly) if i]


def require_equal(actual, expected, description):
    if actual != expected:
        raise ValueError(description)


def polynomial_checks():
    shift = [0, 1]
    p = [1, -1]
    q = [1, -6]
    b = product(shift, [1, -2])
    f = product(b, [1, -2])
    numerator = [[1]]
    for k in range(3):
        multiplier = add(product([k + 2], q), product([6 * (2 * k + 1)], p))
        numerator.append(product(b, add(product(p, q, derivative(numerator[k])),
                                        product(multiplier, numerator[k]))))

    recurrences = (
        (3, 2, [[0, -3, 6], [-16, 303, -353], [-434, 723, 3938],
                [-7980, -10773, -3591]], product([4], f, add([2], product([133], f)))),
        (2, 3, [[0, 8, -21, 10], [16, 25, -73, -145], [420, 867, 594, 135]],
         product([-8], f)),
    )
    for lag, degree, columns, forcing in recurrences:
        certificate = []
        for j, column in enumerate(columns):
            for k, coeff in enumerate(column):
                certificate = add(certificate, product(
                    [coeff], power(f, j), power(p, degree - k),
                    power(q, 2 * (degree - k)), numerator[k]))
        expected = product(forcing, power(p, degree + 2), power(q, 2 * degree + 1))
        require_equal(certificate, expected, f"Lag-{lag} polynomial certificate")
        print(f"Lag-{lag} polynomial certificate: all coefficients agree.")


def finite_checks():
    values = [sum(comb(3*n+2, k) * comb(3*n-k, n-k) for k in range(n+1))
              for n in range(101)]
    require_equal(values[:4], [1, 8, 83, 942], "Initial values")
    for n in range(2, 101):
        second = (n*(2*n-1)*(5*n-8)*values[n]
                  + (-145*n**3+362*n*n-264*n+63)*values[n-1]
                  + 3*(3*n-1)*(5*n-3)*(3*n-2)*values[n-2])
        require_equal(second, 0, f"Lag-2 recurrence at n={n}")
    for n in range(3, 101):
        third = (3*n*(2*n-1)*values[n] + (-353*n*n+1009*n-672)*values[n-1]
                 + (3938*n*n-15029*n+13872)*values[n-2]
                 - 399*(3*n-4)*(3*n-5)*values[n-3])
        require_equal(third, 0, f"Lag-3 recurrence at n={n}")
    print("Direct binomial sums: lag 2 holds for 2 <= n <= 100,"
          " and lag 3 holds for 3 <= n <= 100.")


def translate(poly, offset):
    return [sum(coeff * comb(degree, exponent) * offset**(degree-exponent)
                for degree, coeff in enumerate(poly) if degree >= exponent)
            for exponent in range(len(poly))]


def family_checks():
    n = [0, 1]
    recurrences = {
        2: [([[0, 5], [33, -39], [-96, -12], [-48, 32]], [0, 24]),
            ([[0, -1, 1], [-5, 12, -7], [0, 4, -8]], [])],
        4: [([[0, 714, -3213, 3213], [-1111620, 2143003, -1243758, 209315],
              [-43695840, 29348594, -204156, -1855718],
              [1740070680, -1676444540, 539551200, -58985980],
              product([-1778880], [-5, 2], [-13, 4], [-11, 4])],
             [0, 4080, 119760, 1778880]),
            ([product([3], n, [-1, 3], [-2, 3], [152, -215, 77]),
              [9240, -68846, 198401, -265221, 163411, -37345],
              product([-16], [-3, 4], [-1, 2], [-5, 4], [14, -61, 77])],
             [0, 480])]
    }
    for m, cases in recurrences.items():
        p, q, b = [1, -1], [1, -2*m], [0, 1, -2]
        f = product(n, power([1, -2], m-1))
        nums = [[1]]
        for k in range(5):
            multiplier = add(product([k+2], q), product([2*m*(2*k+1)], p))
            nums.append(product(b, add(product(p, q, derivative(nums[k])),
                                       product(multiplier, nums[k]))))
        values = [sum(comb(m*i+2, k)*comb(m*i-k, i-k) for k in range(i+1))
                  for i in range(101)]
        for polynomials, forcing in cases:
            lag = len(polynomials)-1
            degree = max(len(poly)-1 for poly in polynomials)
            lhs = []
            for j, poly in enumerate(polynomials):
                for k, coeff in enumerate(translate(poly, j)):
                    lhs = add(lhs, product([coeff], power(f, j), power(p, degree-k),
                                           power(q, 2*(degree-k)), nums[k]))
            rhs = []
            for i, coeff in enumerate(forcing):
                rhs = add(rhs, product([coeff], power(f, i), power(p, degree+2),
                                       power(q, 2*degree+1)))
            require_equal(lhs, rhs, f"Family certificate m={m}, lag={lag}")
            for i in range(lag, 101):
                total = sum(sum(c*i**k for k, c in enumerate(poly))*values[i-j]
                            for j, poly in enumerate(polynomials))
                require_equal(total, 0, f"Family recurrence m={m}, n={i}")
            print(f"m={m}, lag={lag}: polynomial certificate and indices {lag}..100 agree.")
    r2 = [[0, 8, -21, 10], [63, -264, 362, -145], product([3], [-1, 3], [-3, 5], [-2, 3])]
    r3 = [[0, -3, 6], [-672, 1009, -353], [13872, -15029, 3938], product([-399], [-4, 3], [-5, 3])]
    for j, poly in enumerate(r3):
        expected = add(product([3], r2[j]) if j < 3 else [],
                       product([-133], translate(r2[j-1], -1)) if j else [])
        require_equal(product([-8, 5], poly), expected, f"Dependence identity coefficient {j}")
    print("Lag-three dependence identity: all coefficients agree.")


def related_checks():
    # With s^2 = 1-8x, write theta^i B = U_i / V_i.
    s, w, v = [0, 1], [1, 0, -1], [3, 1]
    terms = [(product([8], [1, 1]), product(s, v, v))]
    for _ in range(2):
        u, d = terms[-1]
        terms.append((product([-1], w, add(product(derivative(u), d),
                                             product([-1], u, derivative(d)))),
                      product([2], s, d, d)))
    # Multiply the Euler operator by 16 to clear numerical denominators.
    lhs = []
    for i, (a, b, c) in enumerate([(0, 24, -15), (-64, 2, -19), (48, -42, -6)]):
        factor = add([a], add(product([b], w), product([c], w, w)))
        lhs = add(lhs, product(factor, terms[i][0],
                               *(d for j, (_, d) in enumerate(terms) if i != j)))
    require_equal(lhs, product([16], w, *(d for _, d in terms)), "A116881 residual")
    vals = [1] + [sum(2**k*(n-k+1)*comb(n+k-1, k) for k in range(n+1))
                  for n in range(1, 101)]
    for n in range(2, 101):
        require_equal(n*(3*n-4)*vals[n] + (-21*n*n+43*n-10)*vals[n-1]
                      - 4*(3*n-1)*(2*n-1)*vals[n-2], 0, f"A116881 at {n}")
    print("A116881 residual and indices 2..100 agree.")


if __name__ == "__main__":
    polynomial_checks()
    finite_checks()
    family_checks()
    related_checks()
