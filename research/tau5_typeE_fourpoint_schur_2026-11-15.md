# Type E: four-point Schur/Walsh Gram obstruction (15 November 2026)

**[EXACT LOCAL CERTIFICATE — NOT A TYPE-E EXCLUSION]** Inspired by the *four-point level* of Tomar's Lasserre work, not derived from a particular coefficient in his 2.3 GB SDP certificate. The inequality is a standard Schur complement specialized to our midpoint variables; no novelty claim is made.

## Statement and derivation

For selected deep edges write endpoints p_i^(s)=m_i+s z_i and p_j^(t)=m_j+t z_j, with m_i perpendicular to z_i, similarly j; all four endpoints have norm one. Define a=||m_i||^2, b=||m_j||^2, x=m_i.m_j, y=m_i.z_j, z=z_i.m_j, w=z_i.z_j. Their midpoint/Walsh Gram is

    G = [[a,0,x,y],[0,1-a,z,w],[x,z,b,0],[y,w,0,1-b]].

For 0<a<1, G positive semidefinite **if and only if** P>=0, Q>=0, P Q>=R^2, with

    P = a(1-a)b - (1-a)x^2 - a z^2
    Q = a(1-a)(1-b) - (1-a)y^2 - a w^2
    R = (1-a)x y + a z w.

Indeed, Schur-complement the diag(a,1-a) block. Also det(G)=(P Q-R^2)/(a(1-a)). At a=0 or a=1 use G directly without dividing.

Safe cross contacts mean all four x+s z+t y+st w lie in [-1/2,1/2]. These constraints, and even ALL THREE-POINT Gram PSD constraints for the four endpoints, do not imply the four-point Schur determinant constraint.

## Exact counterexample to the weaker LOCAL relaxation

The following are **pseudo-data** (not realizable vectors):

    a=b=1/200, x=0, y=z=3/50, w=19/50 > 1/3.

Internal contacts are -99/100 (deep). Cross contacts are 1/2, -19/50, -19/50, 13/50, all safe. The 4-by-4 endpoint Gram H, ordered p_i+, p_i-, p_j+, p_j-, is

    [[1,-99/100,1/2,-19/50],
     [-99/100,1,-19/50,13/50],
     [1/2,-19/50,1,-99/100],
     [-19/50,13/50,-99/100,1]].

ALL principal minors of sizes 1, 2, 3 are strictly positive. The four order-3 principal minors are 17/10000, 881/250000, 17/10000, 881/250000. But

    det(H)=-2751/100000000 < 0.

Thus pairwise safe, pairwise Cauchy and even every endpoint triple being geometrically feasible do not certify 4-point geometric feasibility. The four-point determinant really rejects an additional rational case.

## Clean symmetric corollary

If a=b, x=0, y=z=t, then 4-point PSD is equivalent to

    1-a-|w| >= 0  and  t^2 <= a(1-a-|w|)

(with 0<=a<=1). For the pseudo-data, t^2=9/2500 exceeds a(1-a-w)=123/40000.

## Type-E investigation and limits

Among the 20 selected edges of Type E, enforce G_ij >= 0 for each of 190 pairings, including the 64 isolated/core safe pairings and all exceptional F3 core pairings. These exact small polynomial inequalities couple the signed mixed Walsh coefficients to the midpoint masses and projected correlation. They can be fed into a rational SOS/KKT or interval certificate alongside the already recorded safe-contact inequalities, Q-frame floor and conditional mixed-energy budget R_mixed<111/40.

**No Type-E contradiction follows from this note.** The 190 local constraints are merely necessary and may not collectively enforce a single global rank-five Gram. No upper bound for tau_5 is improved here. The conservative baseline remains 40<=tau_5<=44; Tomar's independent exact certificate claims tau_5<=43 but has not been rerun by us.

Tomar also reports A(4, arccos(1/3))=14, so a point in a five-dimensional kissing configuration has <=14 *exact* contacts at inner product +1/2. This does NOT constrain the number of nearly +1/2 contacts without a separate stability theorem.

Sources: https://github.com/tejasvi/kissing-numbers-lasserre (v3, paper/main.tex). Earlier internal work: research/tau5_typeE_isolated_core_Walsh_energy_2026-11-07.md and research/tau5_typeE_mixed_Walsh_incidence_2026-11-01.md.

Exact arithmetic verifier: research/tau5_fourpoint_schur_2026_11_15_verify.py.
