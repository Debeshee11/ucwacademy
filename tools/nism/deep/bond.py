# Bond maths helpers (semi-annual coupons, face 100). Used so text and charts agree.
def cfs(c, n):
    k = int(round(n * 2)); return [(i / 2, c / 2 + (100 if i == k else 0)) for i in range(1, k + 1)]
def price(c, y, n):
    return sum(cf / (1 + y / 2) ** (t * 2) for t, cf in cfs(c, n))
def mac(c, y, n):
    p = price(c, y, n); return sum(t * cf / (1 + y / 2) ** (t * 2) for t, cf in cfs(c, n)) / p
def mod(c, y, n): return mac(c, y, n) / (1 + y / 2)
def conv(c, y, n):
    p = price(c, y, n); return sum(cf * (t * 2) * (t * 2 + 1) / (1 + y / 2) ** (t * 2 + 2) for t, cf in cfs(c, n)) / p / 4
def pvbp(c, y, n): return price(c, y, n) * mod(c, y, n) * 0.0001
