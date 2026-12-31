# Theorem E for one coordinate and S = {0,...,k-1}: the least norm of a measure with coefficients 1_S on n >= 0 is Landau's constant
# G_{k-1} = sum_{j<k} (binom(2j,j)/4^j)^2, because it is the norm of f -> sum_{n<k} f^(n) on H^infinity. Compare with sum_{a<=k} 1/a <= C_0 * norm.
g = 0.0; b = 1.0; h = 0.0; out = []
for j in range(0, 10**6):
    g += b*b; h += 1/(j+1); b *= (2*j+1)/(2*j+2)
    if j+1 in (1, 2, 5, 10, 100, 1000, 10**4, 10**5, 10**6): out.append((j+1, round(g, 5), round(h/g, 5)))
print('k, Landau constant G_{k-1}, (sum_{a<=k} 1/a)/G_{k-1}  (tends to pi; C_0 = 28 is allowed):'); [print('  %8d  %.5f  %.5f' % o) for o in out]
