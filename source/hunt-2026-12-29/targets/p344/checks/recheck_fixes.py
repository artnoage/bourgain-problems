#!/usr/bin/env python3
# Replacement texts of RECHECK-PAPER.md (F = needed corrections, R = recommended changes).
# Usage: python3 recheck_fixes.py PAPER.tex OUTDIR
#   checks that PAPER.tex is the version that was read (sha256 below) and that every quoted passage
#   occurs exactly once, and writes two COPIES to OUTDIR: needed.tex (F) and all.tex (F and R).
#   PAPER.tex itself is not changed.
import sys, hashlib, pathlib

SHA = 'fbed252276163c73467c66fef0ad075f9363f9bfb0922fbedceeb131fb5c9b99'

# (number, place, old text, new text)
FIX = []
def fix(i, place, old, new):
    FIX.append((i, place, old, new))

# ======================================================================== F: needed
fix('F1a', 'Section 1.1, p. 1, after (1.2)',
r"""for all $\eps>0$ and all $f$ with Fourier support in the neighbourhood. For""",
r"""for all $\eps>0$ and all $f$ with Fourier support in the neighbourhood. (Taken literally, the regions \eqref{eq:regions} do not cover the whole neighbourhood: near points of the paraboloid with $|\xi|^2\ge\frac34$, which exist for $n\ge4$, it contains points with $|\eta|>2\delta$, and for some $\delta$ a thin layer at the sides of the cube is missing. Therefore we consider in Corollary~\ref{cor:C} functions whose Fourier transform vanishes outside the union of the regions.) For""")

fix('F1b', 'Section 1.2, p. 2, after Corollary C',
r"""So for these exponents the factor $\delta^{-\eps}$ in \eqref{eq:BD3} can be replaced by a constant.""",
r"""So for these exponents, and for $f$ as in Corollary~\ref{cor:C}, the factor $\delta^{-\eps}$ in \eqref{eq:BD3} can be replaced by a constant.""")

fix('F2', 'Section 1.3, p. 2, "Exponential sums"',
r"""For the discrete analogue, moments of exponential sums over points of a paraboloid with integer or rational data, more is known.""",
r"""For the discrete analogue, moments of the exponential sums $\sum_{k\in\Z^d}a_k\,e(k\cdot x+tQ(k))$ with a positive definite quadratic form $Q$, more is known.""")

fix('F3', 'Section 1.4, p. 3, paragraph on Yang',
r"""the two truncations of the remaining pairs \cite[Section~6.8]{Yan26}""",
r"""the two truncations of the remaining pairs \cite[Sections~6.6 and~6.8]{Yan26}""")

fix('F4', 'Section 1.4, p. 3, first bullet',
r"""stay additive. For this the functions take values in Hilbert spaces, and the localisation in frequency and the slots of Section~\ref{sec:raise} are extra coordinates of the Hilbert space, not separate waves (Sections~\ref{sec:windows} and~\ref{sec:raise}).""",
r"""stay additive. Waves with values in a Hilbert space, and slots that are additional components of one wave, are already used in \cite[Definition~6.1 and Section~6.7]{Yan26} and \cite[Sections~2.1 and~5.2]{Wan26}. Here the windows refer to the labels only, and the localisation in frequency, too, is an extra coordinate of the Hilbert space (Section~\ref{sec:windows}).""")

fix('F5', 'Section 1.4, p. 3, third bullet',
r"""the averages are chosen so that they do not increase sup norms, and""",
r"""the averages are chosen so that they increase sup norms at most by a factor close to one, and""")

fix('F6', 'Section 3.2, p. 6-7, after (3.5)',
r"""For each wave $\nst{f_\theta}$ is finite, because the symbol $e(vw^\omega/(\eps s^2))$, multiplied by a cutoff to a neighbourhood of $Z_\theta^\omega$, has a kernel with $L^1$ norm $O((1+|v|)^{n+1})$, uniformly in $\omega$.""",
r"""For each wave $\nst{f_\theta}$ is finite: by (W1) the set $Z_\theta^\omega$ lies in a ball of radius $1$. So $|\tilde f_\theta^\omega(x,v)|\le\int|\widehat{f_\theta^\omega}(z)|\dd z\le C_n\norm{f_\theta^\omega}_2$, and therefore $|\tilde f_\theta(x,v)|\le C_n\norm{f_\theta}_2$ for all $x,v$.""")

fix('F7', 'Section 3.3, p. 9, proof of Theorem A',
r"""Let $M_r$ be the constant for the tolerances of rank $r$. Let $\Lambda$ be a number""",
r"""Let $M_r$ be the constant for the tolerances of rank $r$; here and in $K$ below the exponent is $p_0$, and $2L,2A_0$ take the place of $L,A_0$. Let $\Lambda$ be a number""")

fix('F8', 'Section 3.3, p. 9, proof of Theorem B',
r"""All these tolerances, the constant $C_0$, and the constants $C_\tau$ of the ranks $r<n$ depend on $n$ only.""",
r"""All these tolerances and the constant $C_0$ depend on $n$ only, and the constants $C_\tau$ of the ranks $r<n$ depend on $n$ and $\tau$ only.""")

fix('F9', 'Section 4.1, p. 9, after (4.2)',
r"""Since $|w|\le\eps s^2$, the empty word gives $|F_i|^2\le Cu_i$.""",
r"""We apply \eqref{eq:mod} for fixed $x$ to the components of $U_i$ as functions of $v$. They have their spectrum in $[-1,1]$, since $|w|\le\eps s^2$, and they are bounded by the argument after \eqref{eq:mass}. The empty word gives $|F_i|^2\le Cu_i$.""")

fix('F10', 'Section 4.2, p. 10, before (4.4)',
r"""A function $u_i$ without the argument $t$ is the function $|U_i|^2=u_i(0,\cdot)$.""",
r"""In $|F_i|^2\le Cu_i$ and in convolutions such as $\Psi_t*u_i$ and $W_R*u_i$ the letter $u_i$ without the argument $t$ is the function $|U_i|^2=u_i(0,\cdot)$; in formulas at a point $(t,x)$, such as \eqref{eq:Phi}, it stands for $u_i(t,x)$.""")

fix('F11a', 'Section 6.2, p. 17, "Grids"',
r"""the labels $g_\theta$, $\theta\in\Theta_h$, lie in one interval of length $L_1R$; those with $\theta\in\Theta_l$ lie in one interval of length $L_1R$; and all of them lie in one interval of length $L_0R$.""",
r"""the labels $g_\theta$, $\theta\in\Theta_h$, lie in one cell of length $L_1R$ of the grid; those with $\theta\in\Theta_l$ lie in one cell of length $L_1R$ of the grid; and all of them lie in one cell of length $L_0R$ of the grid.""")

fix('F11b', 'Section 6.2, p. 17, "Colours"',
r"""We split the pairs of all depths into finitely many classes, called \emph{colours}, such that""",
r"""We split the pairs of all depths into at most $5^n(L_0/L_1)^{2n}\log_2(L_0/L_1)$ classes, called \emph{colours}, such that""")

fix('F11c', 'Section 6.2, p. 17, "Colours"',
r"""if there is a pair with this parent.""",
r"""if there is a pair of this colour with this parent.""")

fix('F12', 'Section 10.1, p. 26, after (10.3)',
r"""The symbol of $\partial_\nu$ is $2\pi\iu T(z-z^\omega)_i$, and by \eqref{eq:defectsym}""",
r"""Here $F_i^+$ is the wave of index $i$ with the components $(1+\eta)^{1/2}F_i^\omega(x)$ and $(1+\eta^{-1})^{1/2}\partial_\nu\dot F_i^\omega(x,\nu)$, $0\le\nu\le1$, with the measure $\dd\nu$ in $\nu$; its pieces are formed in the same way from the pieces of $F_i$. The symbol of $\partial_\nu$ is $2\pi\iu T(z-z^\omega)_i$, and by \eqref{eq:defectsym}""")

fix('F13', 'Provenance, p. 29',
r"""The audit concerned the first version and not the present text.""",
r"""The audit concerned the first version. The same auditing agent, with further AI agents as helpers, then read the present text line by line and repeated the computer checks in its notation. It found no false step and asked for a number of small corrections, which have been made.""")

# ======================================================================== R: recommended
fix('R1', 'Section 1.2, p. 1, before Theorem A',
r"""\begin{thmA}\label{thm:A}""",
r"""A set is called \emph{$\rho$-separated} if $|\theta-\theta'|\ge\rho$ for any two different points $\theta,\theta'$ of it.

\begin{thmA}\label{thm:A}""")

fix('R2a', 'Section 1.3, p. 2, "All dimensions"',
r"""is stated as a conjecture in \cite[Introduction]{GMW24} and in \cite[Conjecture~1.1]{OR26}.""",
r"""is stated as a conjecture in \cite[Introduction]{GMW24} and in \cite[Conjecture~1.1]{OR26}. For all $n$ and $2\le p\le\frac{2n}{n-1}$ the estimate \eqref{eq:BD3} with a power of $\log(2/\delta)$ in place of $\delta^{-\eps}$ follows by Minkowski's inequality from a reverse square function estimate of Temur \cite[Theorem~2]{Tem26}, whose proof relies on a manuscript of OpenAI of 25 October 2026.""")

fix('R2b', 'References, new entry before [Wan26]',
r"""\bibitem[Wan26]{Wan26}""",
r"""\bibitem[Tem26]{Tem26} F.~Temur, \emph{The square function estimates for cones in arbitrary dimensions and elliptic quadrics}, arXiv:2611.07085v1, 4 November 2026. Preprint, not refereed.

\bibitem[Wan26]{Wan26}""")

fix('R3a', 'Section 1.3, p. 2, last sentence',
r"""The preprints of 2026 quoted here are not refereed.""",
r"""The preprints of 2026 quoted here are not refereed, and each of them states that AI tools were used.""")

fix('R3b', 'References, p. 29, [Wan26]',
r""" Preprint, not refereed. The record lists the authorship as mixed (human and AI).""",
r""" Preprint, not refereed.""")

fix('R4a', 'Section 1.4, p. 3, paragraph on Wang',
r"""(Both authors refer to Bennett, Carbery and Tao for the use of heat flow for transverse products.)""",
r"""(Both authors refer to Bennett, Carbery and Tao \cite{BCT06} for the use of heat flow for transverse products.)""")

fix('R4b', 'References, new entry before [BD15]',
r"""\bibitem[BD15]{BD15}""",
r"""\bibitem[BCT06]{BCT06} J.~Bennett, A.~Carbery and T.~Tao, \emph{On the multilinear restriction and Kakeya conjectures}, Acta Math. \textbf{196} (2006), no.~2, 261--302; arXiv:math/0509262v1.

\bibitem[BD15]{BD15}""")

fix('R5', 'Section 1.4, p. 3, "New, as far as we know"',
r"""New, as far as we know, is the passage from exponential sums to arbitrary functions with Fourier support in caps.""",
r"""New, as far as we know, is that this method is carried over from exponential sums to arbitrary functions with Fourier support in caps. (For $n=2$ such functions are treated by other methods in \cite{GMW24} and \cite{Du26a}.)""")

fix('R6a', 'Section 1.7, p. 4',
r"""By $C,c>0$ we denote constants that may change from line to line;""",
r"""We write $\avg_Qf$ for the mean value of $f$ over $Q$. By $C,c>0$ we denote constants that may change from line to line;""")

fix('R6b', 'Section 4.1, p. 10, after (4.3)',
r"""for the components of $U_i$ with the word $\bj$ and the parameter $v$,""",
r"""for the components of $U_i$ with the word $\bj$ and the parameter $v$, and $\ell\bj$ for the word $\bj$ with the letter $\ell$ put in front,""")

fix('R7', 'Section 3.2, p. 7, Lemma 3(a)',
r"""and let $a^\omega$ be symbols with $|(a^\omega)^\vee|\le k$ for all $\omega$.""",
r"""and let $a^\omega$ be symbols, measurable in $\omega$, with $|(a^\omega)^\vee|\le k$ for all $\omega$.""")

fix('R8', 'Section 3.3, p. 8, Proposition 6, last sentence',
r"""They do not depend on $p\in I$, $\rho$, $\Lambda$, $L$, $A_0$ and $K$.""",
r"""They do not depend on $p\in I$, $\rho$, $\Lambda$, $L$, $A_0$ and $K$. (The constants $K$ and $M_r$ are those for the exponent $p$.)""")

fix('R9a', 'Section 3.3, p. 8, proof of Lemma 7, beginning',
r"""be as in \eqref{eq:K}. Let $A_1\ge1$ be a constant""",
r"""be as in \eqref{eq:K}; we may assume $E>0$. Let $A_1\ge1$ be a constant""")

fix('R9b', 'Section 3.3, p. 8, proof of Lemma 7, end',
r"""is a system of rank one with mass at most $1$. The definition of $M_1$ gives""",
r"""is a system of rank one with mass at most $1$, and the linear change of variables multiplies $\int|F|^p$ and $E$ by the same factor. So the definition of $M_1$ gives""")

fix('R10', 'Section 4.4, p. 12, "Integration"',
r"""The other terms converge by \eqref{eq:Dfinite}.""",
r"""The other terms converge by \eqref{eq:Dfinite} and, for the term with $\eps^2s^4$, by \eqref{eq:Sq}.""")

fix('R11', 'Section 5.2, p. 14, before (5.10)',
r"""there is a constant $C$ such that outside a set of measure at most""",
r"""there is a constant $C$, which we fix, such that outside a set of measure at most""")

fix('R12', 'Section 5.4, p. 14, "Bounds for f_i"',
r"""Moreover, if $2^k\ge1+|y|^2$, $k\ge1$, then $\hk_{1/2}(y-z)\le C2^{nk/2}\hk_{2^k}(z)$ for all $z$. So \eqref{eq:growth} gives""",
r"""Moreover, let $\bar k\ge1$ be the smallest integer with $2^{\bar k}\ge1+|y|^2$. Then $\hk_{1/2}(y-z)\le C2^{n\bar k/2}\hk_{2^{\bar k}}(z)$ for all $z$. So \eqref{eq:growth} gives""")

fix('R13a', 'Section 5.5, p. 15, beginning',
r"""Let $C$ and $c_2$ be the constants of Lemma~\ref{lem:energy}. We apply Lemma~\ref{lem:detect} for $j=r+1,\dots,n$ with $\eps_0=c_2/(2nC)$.""",
r"""Let $C$, $c_1$ and $c_2$ be the constants of Lemma~\ref{lem:energy}. By \eqref{eq:Dfinite} we can apply Lemma~\ref{lem:detect} for $j=r+1,\dots,n$ with this $c_1$ and with $\eps_0=c_2/(2nC)$; in \eqref{eq:growth} we take the largest of the constants for these $j$.""")

fix('R13b', 'Section 5.5, p. 15, after (5.14)',
r"""On the remaining part of $\cB_j$ we have $x\in\cX_t$, and \eqref{eq:det} gives""",
r"""On the remaining part of $\cB_j$, where we may assume $G>0$, we have $x\in\cX_t$, and \eqref{eq:det} gives""")

fix('R14', 'Section 6.1, p. 16, first sentence',
r"""Let $\delta>0$ be a small constant; it is chosen in Section~\ref{sec:raise}.""",
r"""Let $\delta>0$ be a small constant; it is chosen in Section~\ref{sec:raise}. (From here on $\delta$ always has this meaning. The parameter $\delta$ of the introduction is $\rho^2$; it does not occur any more, and no constant depends on it.)""")

fix('R15', 'Section 6.2, p. 17, "Grids"',
r"""In each coordinate we use five nested grids, with the end points""",
r"""In each coordinate we use five nested grids of half-open intervals, with the end points""")

fix('R16a', 'Section 6.2, p. 17, "Grids" (k is also the depth)',
r"""\rr_0(2^{-k}\Z+\tfrac j5),\qquad k\ge0,\quad 0\le j\le4,""",
r"""\rr_0(2^{-k'}\Z+\tfrac j5),\qquad k'\ge0,\quad 0\le j\le4,""")

fix('R16b', 'Section 6.2, p. 17, "Grids"',
r"""Since $2^k$ is invertible modulo $5$, at each scale $\rr_02^{-k}$ the end points""",
r"""Since $2^{k'}$ is invertible modulo $5$, at each scale $\rr_02^{-k'}$ the end points""")

fix('R17', 'Section 7.1, p. 18, before (7.1)',
r"""where $z,z'$ are frequencies in one component of the windows of a pair of $A$.""",
r"""where, in one component, $z$ is a frequency of one window of a pair of $A$ and $z'$ a frequency of the other window.""")

fix('R18', 'Section 9.1, p. 22, after (9.2)',
r"""For $j\ne i$ let $g_j$ be the label of some frequency in the window $h_j$.""",
r"""For $j\ne i$ let $g_j$ be the label of some frequency in the window $h_j$; if there is none, the left side of \eqref{eq:raise} is $0$.""")

fix('R19', 'Section 10.1, p. 25',
r"""Fix $i$ and let $T=\shh_*/R$.""",
r"""Fix $i$ and let $T=\shh_*/R$. (This number is not related to the linear map $T$ in (W4).)""")

fix('R20', 'Section 10.1, p. 26, "To see this for the suprema"',
r"""for $j\ne i$ the symbol $T(z-z^\omega)_i$ is a smooth function""",
r"""for $j\ne i$ let $z^\omega$ be a reference frequency of $F_j^\omega$; the symbol $T(z-z^\omega)_i$ is a smooth function""")

fix('R21', 'Section 10.1, p. 26, before (10.4)',
r"""Its components have diameters at most $R_0$, and""",
r"""Its components have diameters at most $R_0$. The error of the $k$-th step is multiplied by $2^{\alpha_*(k-1)}$, and $\sum_{k=1}^{k_0}2^{\alpha_*(k-1)}\le(2^{\alpha_*}-1)^{-1}R_0^{-\alpha_*}$, where $\alpha_*$ depends on $n$ only. So""")

fix('R22', 'Section 10.2, p. 27, before (10.8)',
r"""we get, with $\partial_\ell=\partial/\partial y_\ell$,""",
r"""we get, with $\partial_\ell=\partial/\partial y_\ell$ and with the constant $C_n$ of the words in the first term,""")


def main():
    if len(sys.argv) != 3:
        sys.exit('usage: python3 recheck_fixes.py PAPER.tex OUTDIR')
    src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    s = src.read_text()
    if hashlib.sha256(s.encode()).hexdigest() != SHA:
        sys.exit('this is not the version of the paper that was read')
    bad = [(i, s.count(old)) for i, place, old, new in FIX if s.count(old) != 1]
    if bad:
        sys.exit('passages that do not occur exactly once: %r' % bad)
    out.mkdir(exist_ok=True)
    for name, classes in (('needed', 'F'), ('all', 'FR')):
        t = s
        for i, place, old, new in FIX:
            if i[0] in classes:
                assert t.count(old) == 1, (name, i)
                t = t.replace(old, new)
        (out / (name + '.tex')).write_text(t)
    print(len(FIX), 'replacements,', sum(f[0][0] == 'F' for f in FIX), 'of them needed; every quoted passage occurs exactly once')

if __name__ == '__main__':
    main()
