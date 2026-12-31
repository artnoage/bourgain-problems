"""Is the summand A_1 bar-eta^2 of Proposition G8 natural?  (Test for the toy truncation A = 1, no proof.)
The rare label 2 has the slope 1 at ALL scales (probability pi), the conditioned label 1 has amplitude 1/2 and a much smaller eta (so a small t_1).
Then rho^1_2(1) >= 2 rho^1_1(g_1), so Phi'' does not see D g_1 except where |g_1| <= 2 t_1: on this event the clock Delta_J is almost 0,
and |u| should grow linearly with the number of scales until the cut-off at A_1/2 begins, for every A_1."""
from zoom_long import *
if __name__ == '__main__':
    for K1 in (10.0, 20.0):
        for w in (400, 800, 1600, 3200):
            long_run('F3', 0.0, (1.2,), 0.5, 1, w, 1.0, 1, K1=K1, etac=1e-8, dn=0.1, show=[1], old=False)
    long_run('F3, amplitude 1', 0.0, (1.2,), 1.0, 1, 3200, 1.0, 1, K1=10.0, etac=1e-8, dn=0.1, show=[1], old=False)
