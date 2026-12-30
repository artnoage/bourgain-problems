"""Check volume / issue / pages of the bibliography against Crossref (read only)."""
import json
import time
import urllib.parse
import urllib.request

REFS = [
    ("AW09", "Aizenman Warzel On the joint distribution of energy levels of random Schrodinger operators", "J. Phys. A 42 (2009), no. 4, 045201"),
    ("Bas11", "Basko Weak chaos in the disordered nonlinear Schrodinger chain: destruction of Anderson localization by Arnold diffusion", "Ann. Physics 326 (2011), no. 7, 1577-1655"),
    ("BFG88", "Benettin Frohlich Giorgilli A Nekhoroshev-type theorem for Hamiltonian systems with infinitely many degrees of freedom", "CMP 119 (1988), no. 1, 95-108"),
    ("Bo04", "Bourgain Recent progress on quasi-periodic lattice Schrodinger operators and Hamiltonian PDEs", "RMS 59 (2004), no. 2, 231-246"),
    ("Bo06", "Bourgain Nonlinear Schrodinger equation with a random potential Illinois", "Illinois 50 (2006), no. 1-4, 183-188"),
    ("BW07", "Bourgain Wang Diffusion bound for a nonlinear Schrodinger equation Mathematical aspects of nonlinear dispersive equations", "AMS 163, 2007, 21-42"),
    ("BW08", "Bourgain Wang Quasi-periodic solutions of nonlinear random Schrodinger equations", "JEMS 10 (2008), no. 1, 1-45"),
    ("CGK09", "Combes Germinet Klein Generalized eigenvalue-counting estimates for the Anderson model", "JSP 135 (2009), no. 2, 201-216"),
    ("CSW24", "Cong Shi Wu Long-time Anderson localization for the nonlinear random Schrodinger equation on Z^d", "JSP 191 (2024), no. 9, 116"),
    ("CSZ21", "Cong Shi Zhang Long-time Anderson localization for the nonlinear Schrodinger equation revisited", "JSP 182 (2021), no. 1, 10"),
    ("DGHH26", "De Roeck Giacomin Hannani Huveneers Sub-power law decay of the wave packet maximum in disordered anharmonic chains", "Nonlinearity 39 (2026), no. 4, 045002"),
    ("DHP24", "De Roeck Huveneers Prosniak Slow dissipation and spreading in disordered classical systems: a direct comparison between numerics and mathematical bounds", "PRE 109 (2024), no. 4, 044207"),
    ("DHP25", "De Roeck Huveneers Prosniak Long persistence of localization in a disordered anharmonic chain beyond the atomic limit", "CMP 406 (2025), no. 7, 155"),
    ("FKS08", "Fishman Krivolapov Soffer On the problem of dynamical localization in the nonlinear Schrodinger equation with a random potential", "JSP 131 (2008), no. 5, 843-865"),
    ("FKS09", "Fishman Krivolapov Soffer Perturbation theory for the nonlinear Schrodinger equation with a random potential", "Nonlinearity 22 (2009), no. 12, 2861-2887"),
    ("FKS12", "Fishman Krivolapov Soffer The nonlinear Schrodinger equation with a random potential: results and puzzles", "Nonlinearity 25 (2012), no. 4, R53-R72"),
    ("FSW86", "Frohlich Spencer Wayne Localization in disordered, nonlinear dynamical systems", "JSP 42 (1986), no. 3-4, 247-274"),
    ("Huv13", "Huveneers Drastic fall-off of the thermal conductivity for disordered lattices in the limit of weak anharmonic interactions", "Nonlinearity 26 (2013), no. 3, 837-854"),
    ("JKA10", "Johansson Kopidakis Aubry KAM tori in 1D random discrete nonlinear Schrodinger model?", "EPL 91 (2010), no. 5, 50001"),
    ("KKFA08", "Kopidakis Komineas Flach Aubry Absence of wave packet diffusion in disordered nonlinear systems", "PRL 100 (2008), no. 8, 084103"),
    ("Kl11", "Klopp Decorrelation estimates for the eigenlevels of the discrete Anderson model in the localized regime", "CMP 303 (2011), no. 1, 233-260"),
    ("KS80", "Kunz Souillard Sur le spectre des operateurs aux differences finies aleatoires", "CMP 78 (1980), no. 2, 201-246"),
    ("LW24", "Liu Wang Nonlinear Anderson localized states at arbitrary disorder", "CMP 405 (2024), no. 11, 272"),
    ("Min96", "Minami Local fluctuation of the spectrum of a multidimensional Anderson tight binding model", "CMP 177 (1996), no. 3, 709-725"),
    ("WZ09", "Wang Zhang Long time Anderson localization for the nonlinear random Schrodinger equation", "JSP 134 (2009), no. 5-6, 953-968"),
]

for key, query, claimed in REFS:
    url = "https://api.crossref.org/works?rows=2&query.bibliographic=" + urllib.parse.quote(query)
    try:
        with urllib.request.urlopen(url, timeout=40) as r:
            items = json.load(r)["message"]["items"]
    except Exception as exc:
        print(key, "ERROR", exc)
        time.sleep(3)
        continue
    print(f"{key:7s} claimed: {claimed}")
    for it in items[:1]:
        date = it.get("published-print", it.get("published", {})).get("date-parts")
        print("        found:  ", (it.get("title") or [""])[0][:90], "|", (it.get("container-title") or [""])[0],
              "| vol", it.get("volume"), "no", it.get("issue"), "p", it.get("page"), "art", it.get("article-number"), date, it.get("DOI"))
    time.sleep(1.2)
