"""CAS check of the second derivation of Prop. 21 in the mass (Lagrangian) coordinate z:
   dz = lam dy - lam v dt - lam c' ds ;  d_z = c^2 d_y ;  d_s|_z = d_s + c' d_y ;  d_t|_z = D_t = d_t + v d_y."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("cas_identities.py").read())
Ds = lambda e: J.ds(e) + y(c) * y(e)
Dz = lambda e: c ** 2 * y(e)
q = J.new("q"); J.dsrule["q"] = J.new("qs"); J.dtrule["q"] = J.new("qt")
J.dsrule["qt"] = J.new("qst"); J.dtrule["qs"] = J.sym[("qst", 0)]
is0(J.ds(lam) + y(lam * y(c)), "d_s lam = -(lam c')'            (dz closed, part 1)")
is0(J.dt(lam) + y(lam * v), "d_t lam = -(lam v)'             (dz closed, part 2)")
is0(J.ds(lam * v) - J.dt(lam * y(c)), "d_s(lam v) = d_t(lam c')        (dz closed, part 3)")
is0(Ds(Dz(q)) - Dz(Ds(q)), "[d_s|_z , d_z] = 0")
is0(Dt(Dz(q)) - Dz(Dt(q)), "[D_t , d_z] = 0")
is0(Ds(Dt(q)) - Dt(Ds(q)), "[D_t , d_s|_z] = 0")
is0(Ds(v) - Dz(Dz(v) / c ** 3) / 2, "d_s|_z v = (1/2) d_z(c^-3 v_z)")
is0(Dt(c) - y(v) * c / 2, "D_t c = v'c/2")
is0(Ds(h) - Dz(Dz(h) / c ** 3), "d_s|_z h = d_z(c^-3 h_z)")
is0(Ds(hdot) - Dz(Dz(hdot) / c ** 3) + sp.Rational(3, 2) * Dz(y(v) * y(h) / c), "d_s|_z hdot = d_z(c^-3 hdot_z) - (3/2) d_z(c^-1 v' h')")
# law: T_z = c^2 (u+F),  -d_s|_z T = d_z[ c^-1 (u-F) ]
is0(Dz(T) - c ** 2 * (u + Fi), "T_z = c^2(u+F)")
is0(-Ds(T) - Dz((u - Fi) / c), "-d_s|_z T = d_z[c^-1 (u-F)]")
P_ = Dtu + sp.Rational(3, 4) * y(v) * Fi + y(v) * u / 4
is0(Dz(om) - c ** 2 * (P_ + H), "omega_z = c^2 (P+H)")
is0(-Ds(om) - Dz((P_ - H) / c), "-d_s|_z omega = d_z[c^-1 (P-H)]")
is0(-Ds(om ** 2) - (Dz(2 * om * (P_ - H) / c) - 2 * c * (P_ + H) * (P_ - H)), "energy density: -d_s|_z omega^2 = d_z[..] - 2c(P^2-H^2)")
