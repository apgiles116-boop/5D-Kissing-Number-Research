# Type E alternative matchings: double-contact sign and sharp four-cross SOS (21 November 2026)

**[EXACT ALGEBRAIC LEMMA — CONDITIONAL TYPE-E APPLICATION; NOT A TYPE-E EXCLUSION]**

This note combines the established alternative-F3 matching-incidence graph, the strict midpoint anti-correlation in its double-deep block, and a new explicit sum-of-squares decomposition of the remaining four-core midpoint interactions. The algebra is standalone; application uses the previously retained Type-E graph/mass/harmonic certificates. No claim of a new global kissing bound is made.

## Exact matching incidence

The ten F3 deep edges are
`02,04,05,14,17,23,27,36,56,57`. The alternative perfect matchings are
`P1=02|14|36|57` and `P2=05|14|27|36`. For each, exactly one pair of matched edges has **zero** cross-deep contacts, one *disjoint* pair has **two** cross-deep contacts, and the four remaining matched-edge pairings each have **one** cross-deep contact. Relabel the four selected matching edges so that the zero-contact pairing is 12 and the double-deep pairing is 34. The four singleton pairings are therefore 13,14,23,24.

For the double-deep 34 block, the two negative deep contacts occupy opposite corners of its 2x2 endpoint Walsh matrix, while the other two contacts are safe. The established signed-Walsh argument proves

\[
B_{34}:=m_3\cdot m_4<0.
\]

This strict sign, not merely the existence of five possible exceptions, is essential below.

## Core sign-sensitive inequality and explicit SOS identity

Write the four matched-edge endpoints as `m_i ± z_i`, with `m_i·z_i=0`, and let `A_C=sum_i ||m_i||^2`. On any positive-projective-defect pairing `ij`, define

\[
d_{ij}=|z_i\cdot z_j|-\frac12>0,\qquad
\ell_{ij}=|m_i\cdot z_j+s_{ij}z_i\cdot m_j|,\quad
s_{ij}=\mathrm{sgn}(z_i\cdot z_j).
\]

The two corresponding endpoint kissing inequalities give the nonnegative slack

\[
\epsilon_{ij}=-m_i\cdot m_j-d_{ij}-\ell_{ij}\ge0.
\]

**Hypothesis for this branch:** all four singleton blocks 13,14,23,24 have positive projective defect. The double-deep block 34 may have either positive or zero projective defect. Define `t_ij=d_ij+ell_ij` for the four positive singleton blocks, and define `t_34=d_34+ell_34` if 34 has positive defect, or `t_34=0` otherwise. Put `T=sum_{ij in {13,14,23,24,34}} t_ij` and `epsilon_ij=-m_i·m_j-t_ij`. The four singleton slacks are nonnegative. The 34 slack is also nonnegative: by the endpoint inequality when active, and by `-B_34>0` when inactive.

Now introduce the four midpoint averages/differences

\[
p=\frac{m_1+m_2}{2},\quad
a=\frac{m_1-m_2}{2},\quad
q=\frac{m_3+m_4}{2},\quad
b=\frac{m_3-m_4}{2}.
\]

Exact polarization yields

\[
A_C=2(\|p\|^2+\|a\|^2+\|q\|^2+\|b\|^2),\qquad
\sum_{ij\in E}m_i\cdot m_j=4p\cdot q+\|q\|^2-\|b\|^2,
\]
where `E={13,14,23,24,34}`, and `B_34=||q||^2-||b||^2<0`.

**[PROVED EXACTLY: signed four-cross SOS]**

\[
\boxed{
\frac{A_C}{\sqrt 2}-T
=\sum_{ij\in E}\epsilon_{ij}
+\sqrt2\,\|p+\sqrt2\,q\|^2
+\sqrt2\,\|a\|^2
+(\sqrt2-1)(-B_{34}).
}
\]

Every term on the right is nonnegative, and the final one is **strictly positive** because 34 is double-deep. Consequently,

\[
\boxed{T<A_C/\sqrt2.}
\]

The strict inequality controls *both* positive raw projective defect and the sign-sensitive mixed leakage of the four singleton pairings (plus the double block if active). It applies when all four singleton pairings have positive defect, **not** automatically to arbitrary subsets of the four. There is no assumption about D5 labeling, core coplanarity, or the 20-line Q rank.

The improvement over the unrestricted K4-minus-edge spectral coefficient `gamma=(sqrt(17)-1)/4=0.780776...` is possible because the F3 double-deep constraint imposes `B_34<0`. Here the coefficient is `1/sqrt2=0.707106...`, with an explicit positive sign/variance penalty. Equality is impossible for a strict double-deep contact.

## Conditional numerical relevance and limitations

Under just the retained conservative Type-E midpoint ceiling `A_C<=A<=383/504`, the bound gives `T<(383/504)/sqrt2≈0.5374`; that alone does **not** beat the retained unconditional raw-defect cap `<0.441401`. 

If the separately retained isolated-center harmonic/mass certificate `A<=0.5669250570...` is adopted (with its original hypotheses and proof-audit status), then

\[
T<0.5669250571/\sqrt2<0.400877.
\]

For a fully rational, deliberately weaker comparison, `A<567/1000` and `1/sqrt2<5/7` imply `T<81/200=0.405`, already stronger than `0.441401` *in this four-singleton-active alternative-matching branch*. The inequality is a **branch-specific constraint**, not an improved universal raw-defect cap, and it is still compatible with the retained Type-E energy resources.

**[OPEN]** No proof that all four singleton blocks have positive defect in every mass-selected alternative F3 matching. The remaining subset cases, the five/six-core mixed Walsh Schur constraints, the Q-frame/safe-correlations interface and all non-Type-E graph branches remain open. Global conservative status remains `40<=tau_5<=44`. The previously recorded high-center exclusion is conditional on its upstream certificates; this note does not change that status.

Verification: `research/tau5_typeE_alt_matching_double_sign_SOS_2026-11-21_verify.py`. Previously established deep graph/sign input: `research/tau5_typeE_mixed_Walsh_incidence_2026-11-01.md`. Four-point local Gram constraints: `research/tau5_typeE_fourpoint_schur_2026-11-15.md`.
