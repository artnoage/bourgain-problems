"""Sanity test of cas_identities.py: wrong versions of the identities must be rejected."""
import io, contextlib
src = open('cas_identities.py').read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
print('--- mutants (every line must say FAIL)')
check('(2.2) with -1 instead of -5/4', dn(p) - (D(D(p)) / 2 - a * D(p) - sp.Rational(3, 2) * k * p))
check('(3.4) with V instead of V/2', dn(r) - (-L(r) - 2 * r * D(r) + V * r + D(v)))
check('(3.5) with f = V - d', dn(rb) - (D(D(rb)) - a / 2 * D(rb) + 2 * rb * D(rb) + V / 2 * rb + D(V - d) / 2))
check_int('(3.9) with -1 (D rbar)^2', dn(rho * rb ** 2) - rho * ((v - d + V) * rb ** 2 + rb * D(f) - 1 * D(rb) ** 2), fl39)
check_int('(3.13) with -1 instead of -4/3', dn(rho * al) - rho * al * (-1 + v - d + e / 2 + p + 2 * rh * rb + a * rh + 2 * D(rb)), fl313)
print('Euler operator, (3.13) true :', euler_zero(P313))
print('Euler operator, (3.13) wrong:', euler_zero(dn(rho * al) - rho * al * (-1 + v - d + e / 2 + p + 2 * rh * rb + a * rh + 2 * D(rb))))
print('Euler operator, (3.9) true :', euler_zero(P39))
print('Euler operator, (3.9) wrong:', euler_zero(dn(rho * rb ** 2) - rho * ((v - d + V) * rb ** 2 + rb * D(f) - 1 * D(rb) ** 2)))
