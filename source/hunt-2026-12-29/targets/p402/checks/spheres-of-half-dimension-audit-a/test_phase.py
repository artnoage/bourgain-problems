"""Phase of a product l m R (used in finding S3 of the report and in 4.2 of NOTE-OBSTRUCTION-DIMENSION-FIVE.md; no part of a proof):
   log lam_{lmR} = log lam_l + log lam_m + log lam_R - 2 log|p_m-q_l| - 2 log|p_R-q_m| + 2 lam_m <J(q_l-p_m), O_m J(p_R-q_m)> + O(lam_m^2)."""
src = open('test_chain.py').read().split("def run(")[0]
exec(src)
mp.mp.dps = 80
random.seed(3)
for e in (3, 6, 9):
    w = R(0)
    for _ in range(200):
        d = random.randint(1, 5)
        while True:
            l = Mob(rnd_vec(d), rnd_vec(d), R(10)**random.uniform(-3, 0), rnd_orth(d)); r = Mob(rnd_vec(d), rnd_vec(d), R(10)**random.uniform(-3, 0), rnd_orth(d))
            m = Mob(rnd_vec(d), rnd_vec(d), R(10)**-e*R(random.uniform(.5, 2)), rnd_orth(d))
            if mp.sqrt(nrm2(sub(m.p, l.q))) > .3 and mp.sqrt(nrm2(sub(r.p, m.q))) > .3: break
        P = compose_by_images(compose_by_images(l, m), r)
        lhs = mp.log(P.lam)-mp.log(l.lam)-mp.log(m.lam)-mp.log(r.lam)+mp.log(nrm2(sub(m.p, l.q)))+mp.log(nrm2(sub(r.p, m.q)))
        rhs = 2*m.lam*dot(J(sub(l.q, m.p)), matvec(m.O, J(sub(r.p, m.q))))
        w = max(w, abs(lhs-rhs)/m.lam**2)
    print("lam_m ~ 1e-%d: max |error|/lam_m^2 = %s" % (e, mp.nstr(w, 5)))
