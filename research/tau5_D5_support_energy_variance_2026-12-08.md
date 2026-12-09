# D5 support-energy anisotropy identity (2026-12-08)

**PROVED EXACTLY: weighted-D5 algebra. CONDITIONAL/OPEN: application to general Type E.** This is an explicit coordinate-support decomposition of previously recorded frame variance, **not** a stronger unconditional numerical bound. Conservative global proved range: **40 <= tau_5 <= 44**.

## Full-D5 alignment assumption

Use all twenty projective D5 root directions in R^5, labeled by ten coordinate supports ij, 1 <= i < j <= 5, and signs s = +/-:

\[
v_{ij}^{\pm}=(e_i\pm e_j)/\sqrt{2}, \qquad
z_{ij}^{\pm}=\sqrt{1-a_{ij}^{\pm}}\,v_{ij}^{\pm}.
\]

In the motivating Type-E setting, a would denote the midpoint norm-squared of the corresponding antipodal pair; however, **full twenty-line D5 alignment is not established for the general Type-E branches**. The algebraic identities below hold for arbitrary real a. A geometric interpretation typically has 0 <= a_{ij}^s <= 1/4.

Define

\[
p_{ij}=a_{ij}^{+}+a_{ij}^{-},\quad
h_{ij}=a_{ij}^{+}-a_{ij}^{-},\quad
d_i=\sum_{j\ne i}p_{ij},\quad
A=\sum_{i<j}p_{ij},\quad
U=\sum_{i<j,s}(a_{ij}^{s})^2.
\]

Thus sum_i d_i=2A. Put Z=sum_{ij,s} z_{ij}^s(z_{ij}^s)^T and T=tr(Z)=20-A. The frame variance is V=||Z-(T/5)I_5||_F^2.

## Exact coordinate-support sum of squares

The projectors on a given support ij have diagonal entries 1/2 in positions i and j and off-diagonal entries +/-1/2. Therefore

\[
Z_{ii}=4-\tfrac12d_i,\qquad Z_{ij}=-\tfrac12h_{ij}\quad(i\ne j).
\]

Because T/5=4-A/5, taking diagonal and off-diagonal Frobenius squares proves

\[
\boxed{
V=\frac14\sum_{i=1}^{5}\left(d_i-\frac{2A}{5}\right)^2
 +\frac12\sum_{i<j}(a_{ij}^{+}-a_{ij}^{-})^2.
}\tag{1}
\]

**Equality characterization:** V=0 precisely when d_i=2A/5 for all five coordinates *and* a_{ij}^+=a_{ij}^- on every support. The two nonnegative terms describe (i) coordinate-support degree imbalance and (ii) imbalance between the two D5 signs on each support. Both terms are invariant under signed coordinate permutations, with the sign action potentially exchanging the +/- lines on a support.

As a simple illustration, if just one support ij carries total energy A, then V=3A^2/10+h_{ij}^2/2, at least 3A^2/10. This is **not** a universal lower bound at fixed A, since balanced energies can make V vanish.

## Independent cross-check with established Q-frame formulas

Among the ten coordinate supports there are exactly 30 unordered adjacent support pairs S,T sharing a single coordinate. Define J_a=sum_{S~T} p_S p_T. Each pair of adjacent supports contributes four line correlations whose unweighted squared inner products equal 1/4; orthogonal supports and opposite-sign lines on one support contribute zero. Consequently, for Q=sum_{alpha<beta}(z_alpha.z_beta)^2,

\[
Q=\frac14\sum_{S\sim T}(2-p_S)(2-p_T)
=30-3A+\frac14J_a. \tag{2}
\]

Using sum_i d_i^2=2 sum_S p_S^2+2J_a and U=(1/2)sum_S(p_S^2+h_S^2), equation (1) becomes

\[
V=U-\frac{A^2}{5}+\frac12J_a. \tag{3}
\]

This is **exactly** the earlier weighted-D5 identity, in
[tau5_D5_weighted_Q_spectrum_and_cap_gap_2026-10-29.md](tau5_D5_weighted_Q_spectrum_and_cap_gap_2026-10-29.md).
Equations (2) and (3) also satisfy the general five-dimensional trace identity

\[
Q=30-3A+\frac{A^2}{10}-\frac12U+\frac12V. \tag{4}
\]

This decomposition **does not** identify the six-dimensional D5 Q-Gram kernel with the at most six exceptional Type-E pairings, and it cannot be transferred merely from a sixteen- or seventeen-line labeling.

## Auditor's exact verifier

Run from the repository root:

    python3 research/verify_tau5_D5_support_energy_variance_2026_12_08.py

The dependency-free verifier constructs the complete weighted 5x5 frame, and the pairwise projected Q-sum, as sparse rational polynomials in all **twenty independent** energy variables. It compares coefficients exactly for the projector entries and (1)--(4): no floating point, no random sampling, and no numerical optimization.

## OPEN / suggested next question

A useful next investigation is whether the already established sign-sensitive endpoint and Gram constraints can *force* a positive support-degree or +/- sign-imbalance penalty **under a justified approximate twenty-line D5 correspondence**, or yield a label-free surrogate. No such transfer, quantitative penalty, or Type-E contradiction has been proved here.

Retain earlier assumptions and audits, including F3 broom mass M(F3)<=89, matching M(P)>=S/2-28/3, and the original center/harmonic/Q status labels. Canonical and alternative Type E, Types C and D, generic e>=27 and non-isolated branches remain open. Sparse e=23/24 classifications retain the hypothesis delta(G)>=1. **Global proved range unchanged: 40 <= tau_5 <= 44.**
