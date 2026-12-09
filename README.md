# Five-dimensional kissing number — research ledger

**Status (2026-10-09): OPEN.** Established global range: **40 ≤ τ₅ ≤ 44**. No claim that τ₅ = 40 is proved.

This repository starts with a *provenance-conscious mathematical audit*, not a completed proof. The full derivations and scripts are retained in the research correspondence; this ledger identifies statements that still need upstream certification.

## Consolidated baseline (2026-09-05; retained, not independently reproved here)

- A hypothetical 41-code has triangle-free deep graph G with α(G)≤20 and e(G)≥23. Sparse e=23/24 classifications **require** δ(G)≥1.
- Isolated-center graph H=G−x₀ has 40 vertices, α(H)≤19, e(H)≥25; e=25 and e=26 types A,B are excluded. Types C,D,E and e≥27 remain open.
- Type E: H=16K₂ ⊔ F₃. Retained exact mass inequalities: star sum ≤70/3; M(F₃)≤89; some F₃ matching P satisfies M(P)≥S/2−28/3; twenty deep edges total mass ≥2137/6, yielding A=Σ||mᵢ||²≤383/504.
- The zero-midpoint, 21-line boundary is excluded using Musin (2008), §5 and Boyvalenkov (1993); **do not** assert D₅ uniqueness.
- Of 190 pairings, 184 are safe and at most six F₃ core pairings may exceed projective correlation 1/2. Retained raw positive defect ≤1780062775/4032758016; homogeneous bound ≤5792292955405/4129544208384.
- Uniform two-sided three-point SDP at μ=1/2 saturates 21 (degrees 4/4 through 6/6); not a viable primary separation route.
- D₅ Q-Gram rank 14, nullity 6. Six zero eigenvalues are automatic dimension counting for 20 vectors in Sym₀(5), **not** evidence identifying six exceptional pairings.

## Audit (2026-10-09)

**CHECKED algebraically/exhaustively within the audit:** a singleton F₃ cross-contact has positive raw defect ≤1/8, while a double-contact pair has bound ≤1/4; for the ten-edge F₃ matching representative, the three perfect matchings have patterns (1,1,1,1,1,1) and two copies of (0,1,1,1,1,2). The capped-defect convex envelopes are ≈0.064340215418 (all-singleton) and ≈0.122445684168 (double pattern). The midpoint-energy envelope estimates are E₋≤243 A_C²/512 and E₋≤75 A_C²/128 respectively.

**CONDITIONAL implications:** combining the upstream energy ceiling, raw-defect cap, and claimed twenty-direction Q-rank floor L=31747673717745523/57813618917376000 gives safe-plus-subthreshold squared-deficit lower estimates ≈0.484798107217 (all-singleton) and ≈0.426692638467 (double). These are **not** independent proofs of the upstream hypotheses.

**OPEN / verification needed:** independently reproduce the full upstream energy and defect certificates and the refined spectral interlacing estimate; derive an incidence-sensitive *upper* bound contradicting the necessary squared-deficit floor, or find another exact obstruction. Types C,D and generic e≥27 remain open.

**Historical caution:** do not regress to superseded claims M(F₃)≤94 or M(P)≥S/2−343/32.

This ledger is deliberately conservative. A passing arithmetic script does not prove its geometric assumptions.

## New exact F3 all-singleton matching lemma (2026-10-10)

**PROVED for a specific matching, not a Type-E elimination:** For the perfect matching `04|17|23|56` of the ten-edge F3, oriented as `(0,4),(7,1),(2,3),(5,6)`, the six remaining deep contacts each link different matched pairs with matching endpoint signs. For its four midpoints, let `C=Σ||m_i||²` and `N=Σ_{i<j}(-m_i·m_j)_+`. The analytic signed-Gram and Cauchy–Schwarz argument proves `C−N > 1/[24(4−C)] ≥ 1/96`. An optional improvement `C−N>125/11802` depends on a separate, not independently recertified `C>33/500` lemma.

**Crucial limitation:** the F3 Delsarte-mass theorem chooses some perfect matching, which need not be this all-singleton matching. **No** transfer to the mass-selected 20-edge bound or Type-E exclusion is claimed. See [the full proof](research/tau5_typeE_F3_singleton_signed_gram_stability_2026-10-10.md) and [the rational checker](research/tau5_typeE_F3_singleton_signed_gram_stability_2026-10-10.py). The global proved range is still `40≤τ₅≤44`.

## Current Type-E research checkpoint (2026-10-28)

**PROVED EXACTLY (algebra; Type-E consequences conditional on retained graph/mass/endpoint lemmas):** A full frame/safe-mixing SOS identity now retains the isolated fourth energy `U_I`, the nonnegative midpoint-wedge dispersion `Omega`, the core-orthogonality slack and the 184-safe-pair residual. The scalar mass-concavity inputs give `A <= Astar ≈ 0.6510370131` and `U <= Ustar ≈ 0.1389603132`, with an exact stability inequality showing that near-saturation forces isolated fourth energy and therefore positive frame/mixing cost.

**New effective corrected-harmonic core defect ceilings:** `183/1024` for the P1/P3 matchings and `6173/51200` for P2. These are *after* subtracting a rigorously retained core-orthogonality penalty; they are **not** bounds on the raw quartic defect alone. The earlier 2026-10-09 and 2026-10-27 numerical envelopes are historical and should not be substituted for these conditional caps.

See [the 2026-10-28 derivation](research/tau5_typeE_isolated_wedge_and_separable_defect_2026-10-28.md) and [exact SymPy verifier](research/tau5_typeE_isolated_wedge_defect_2026-10-28_verify.py).

**OPEN:** No Type-E contradiction; Types C, D, generic e>=27 and non-isolated branches also remain open. The sparse e=23/e=24 classification is conditional on delta(G)>=1. **Global proved range: 40<=tau_5<=44.**


## Delsarte nondeep-slack / Q-frame stability bridge (2026-10-28)

**PROVED EXACTLY, conditional on retained Type-E graph/mass inputs:** Instead of discarding negative Delsarte polynomial contributions from the 794 nondeep pairs, define `N=Σ_nondeep[-7t²(4t²−1)]≥0`. This splits into the 40 isolated-center contacts, 736 contacts across the 184 fully safe selected-edge pairings, and 18 other safe F3 core contacts. The exact scalar mass bounds now include `A+(r/15)N≤Astar` and `U+(r²/15)N≤Ustar`, where `r=D^{-1}(15)≈0.11125520695`, `Astar≈0.65103701309`, and `Ustar≈0.13896031317`.

The sharp elementary contact-quantization inequality `-F(t)≥(21/4)min(|t|,1/2−|t|)²` yields an explicit second-order stability penalty. The Q-frame identity then strengthens the 184-safe squared-correlation lower bound by `cN*N`, with `cN≈0.02169788199`, plus frame-variance and unused core-cap slack. The center row and 184 safe pairings now enter the mass/Q interface **quantitatively**. This is **not** a Type-E contradiction, and the global proved range remains `40≤τ₅≤44`.

See [derivation](research/tau5_typeE_Delsarte_safe_slack_mass_stability_2026-10-28.md) and [SymPy verifier](research/tau5_typeE_Delsarte_safe_slack_mass_stability_2026-10-28_verify.py).


## Isolated-center harmonic gap (2026-10-28)

**[PROVED EXACTLY — isolated-center theorem]** Retaining the positive degree-2/degree-4 harmonic remainder in the 41-point Delsarte mass identity and using the 40 nondeep contacts at the isolated center gives a rational SOS/contact-quantization gap of **2595/256 = 10.13671875**. This strengthens the deep mass lower bound from 410+N to at least 410+2595/256 plus the remaining noncenter nondeep slack.

**[PROVED EXACTLY — conditional Type E]** Combining this gap with the retained F3 broom and matching mass certificates yields **A <= 0.5669250570031576**, **U <= 0.1282700463200052**, and a *joint* projected squared-correlation floor **>=28.2677055569327**. The separate maximum for U occurs at a different scalar endpoint from the joint Q-floor minimum; the proof handles that distinction. Conditional six-core caps give 184-safe squared-mass floors **26.4200493069** (P1/P3) and **26.4864555569** (P2).

See [full proof](research/tau5_typeE_isolated_center_harmonic_gap_2026-10-28.md) and [exact verifier](research/tau5_typeE_isolated_center_harmonic_gap_2026-10-28_verify.py). These supersede the weaker scalar ceilings in the preceding October notes when the isolated-center and F3 mass hypotheses are retained. **[OPEN]** No Type-E exclusion or change to global **40<=tau_5<=44**.


## Isolated-center directional Q-frame gap (2026-10-28)

**[PROVED EXACTLY — conditional Type E]** The isolated-center second-moment row forces nonzero directional variance in the 20-vector projected frame. Coupling the harmonic center-row estimate to the mass-concavity scalar envelopes yields the strengthened global squared-correlation bound **>=28.3885724064515**, superseding the earlier conditional 28.2677055569 floor. More precisely, with x the midpoint energy on the 16 isolated selected edges and B_v=sum_i(v.m_i)^2 for the isolated center v, the bound is

    sum_{i<j}(z_i.z_j)^2 >= L0 + (27/56)*x + (9/20)*B_v + (5/8)*B_v^2,

where L0=28.3885724064515... is an explicitly defined algebraic constant. The proof includes an exact rational derivative certificate; no D5 labeling or new SDP is used. Under retained F3 six-core caps, the 184-safe squared-correlation floors improve to **26.5409161564515** (P1/P3) and **26.6073224064515** (P2), with the same extra penalties.

See [derivation](research/tau5_typeE_center_frame_directional_gap_2026-10-28.md) and [SymPy verifier](research/tau5_typeE_center_frame_directional_gap_2026-10-28_verify.py). **[OPEN]** No Type-E contradiction; global range still **40<=tau_5<=44**.


## Center-contact quantization and exact KKT refinement (2026-10-28)

**[PROVED EXACTLY — conditional Type E]** Retaining the isolated-center fourth-harmonic row's nondeep-contact slack produces a new exact two-branch inequality. If the center second moment `s=sum_{w!=v}(v.w)^2` is at least 7, the sixteen isolated-edge midpoint energy obeys `x<=D^{-1}(5/64)=0.000399120052...`, and the total Delsarte slack of all 794 nondeep pairs satisfies `N<=5/64`. Thus **at most five** nondeep scalar products can be at distance at least 1/20 from `{0,+/-1/2}`. This is a necessary near-integrality condition, not a combinatorial classification.

A two-variable rational KKT/resource-exchange argument, combined with the preceding directional frame result for `s<=7`, improves the conditional global projected squared-correlation floor to **28.38917770968655...**. The conditional 184-safe-pair floors are now **26.54152145968655** (P1/P3) and **26.60792770968655** (P2). The gain over 28.3885724 is small but certified without numerical optimization or a generic SDP.

See [derivation](research/tau5_typeE_center_quantized_KKT_2026-10-28.md) and [exact rational verifier](research/tau5_typeE_center_quantized_KKT_2026-10-28_verify.py). **[OPEN]** Type E remains unresolved; global proved range remains **40<=tau_5<=44**.


## High-center binary-contact and signed-Gram reduction (2026-10-28)

**[PROVED EXACTLY — conditional on retained Type-E high-center mass/harmonic certificates]** In the branch where the isolated-center second moment `s>=7`, the global nondeep Delsarte slack is at most `5/64` and the isolated-edge midpoint energy `x<1/2500`. Every nondeep scalar product is either `|t|<1/9` or `|t|>12/25`. Exactly **28 of the 40 center contacts are high**, and **12 low**. Among the 120 pairings of the 16 isolated deep edges, every pairing has either four low or four high contacts with forced alternating signs. The 16 projected vectors consequently have **at least 71 high-correlation pairings** (via the rank-five Welch bound and the tiny low-contact squared-mass budget).

The 184 safe Walsh blocks admit a discrete `(1/8)Z` rounding with total coefficient squared error at most `5/1344`. More strongly, the true rank-five Gram matrix of the isolated center plus the sixteen isolated projected vectors is within Frobenius distance **<1/8** of a symmetric half-integral 17-by-17 matrix `Ghat`, with `2Ghat` integral, diagonal 2, off-diagonal 0 or ±1. An exact determinant-integrality argument forces **rank(Ghat)<=8**, equivalently its signed adjacency matrix has eigenvalue -2 with multiplicity >=9. **No PSD or rank-five property is claimed for the rounded matrix.**

This reduces the high-center branch to a finite signed-graph/rank problem; it does not eliminate Type E or resolve the low-center branch. See [the proof](research/tau5_typeE_high_center_binary_rank8_2026-10-28.md) and [exact rational verifier](research/tau5_typeE_high_center_binary_rank8_2026-10-28_verify.py). Global proved range remains **40<=tau_5<=44**.


## High-center rank-seven and binary-rank-six upgrade (2026-10-28)

**[NEW, EXACT — conditional on the preceding high-center certificates]** On the two contact intervals already proved for the \(s\ge7\) branch, the nondeep quantization polynomial obeys the sharper inequality \(7t^2(1-4t^2)\ge(539/81)\rho(t)^2\), where \(\rho(t)=\min(|t|,1/2-|t|)\). Consequently, the true rank-five PSD 17-vector Gram \(G\) and its half-integral rounding \(\widehat G\) satisfy the stronger exact bound
\[
\|G-\widehat G\|_F^2<158205281/13475000000<1/81.
\]
An inertia-sensitive determinant/integrality argument, verified by 50 rational comparisons, upgrades the previous **rank(\(\widehat G\)) \(\le8\)** to **rank(\(\widehat G\)) \(\le7\)**. Thus the signed adjacency \(2\widehat G-2I\) has eigenvalue \(-2\) with multiplicity at least **10**. Modulo two, the unsigned adjacency matrix is alternating, hence has **binary rank at most 6** and binary nullity at least 11. An exact Schur-complement/star-complement formulation reduces the remaining high-center classification to at most seven base vertices and columns from \(\{-1,0,1\}^7\).

See [the exact proof and finite reduction](research/tau5_typeE_high_center_rank7_2026-10-28.md) and [Fraction verifier](research/tau5_typeE_high_center_rank7_2026-10-28_verify.py). The old rank-eight statement is retained above only as historical context. **[OPEN]** Neither high-center nor low-center Type E is excluded; Types C, D, generic \(e\ge27\), and non-isolated branches remain open. **Global proved range unchanged: \(40\le\tau_5\le44\).**


## High-center 82-support and determinant-four pruning (2026-10-28)

**[NEW, EXACT — conditional on the retained high-center certificates]** The rank-five Welch inequality applied to the isolated center plus sixteen projected isolated-edge vectors, combined with the nondeep slack bound `N<=5/64`, forces **at least 82** high/rounded-nonzero pairings among the 136 possible pairs (previously 81). If the center has exactly ten high isolated-edge neighbors, at least **72** of the 120 isolated-isolated pairings are high (previously 71).

The stronger `||G-Ghat||_F<1/9` estimate also gives a sharp integral restriction on any nonsingular principal seven-by-seven block `T` of `2Ghat`: **det(T) is one of -4,-2,2,4**. Therefore a rank-seven rounded candidate necessarily has binary unsigned-support rank **exactly six**; candidates of binary rank at most four have rounded real rank **at most six**. This reduces the exact star-complement base enumeration, without assuming the rounded matrix is PSD or rank five.

See [proof](research/tau5_typeE_high_center_82_support_det4_2026-10-28.md) and [Fraction verifier](research/tau5_typeE_high_center_82_support_det4_2026-10-28_verify.py). **[OPEN]** Type E remains unresolved, including the low-center branch; global proved range remains **40<=tau_5<=44**.


## High-center exact finite rank-six reduction (2026-10-28)

**[NEW — EXACT FINITE CERTIFICATE, CONDITIONAL ON RETAINED HIGH-CENTER INPUTS]** An exhaustive switching-normalized signed-graph atlas calculation, using integer characteristic polynomials and exact rational real-root counts (not numerical eigenvalues), improves the rounded 17-vector Gram bound from **rank at most seven to rank at most six**. The 197629 seven-vertex signed representatives reduce to 13812 determinant-eligible cases, 4802 distinct characteristic polynomials, and exactly two bases compatible with the rank-five PSD Frobenius proximity. Each has 112 possible eighth-vertex Schur-complement columns, and all 224 extensions violate an exact rational spectral-gap inequality. Therefore the rounded signed adjacency has eigenvalue **-2 with multiplicity at least eleven**. This is not a Type-E exclusion, and the low-center branch remains open.

See [the exact proof](research/tau5_typeE_high_center_rank6_exact_atlas_2026-10-28.md) and [the executable integer/rational verifier](research/tau5_typeE_high_center_rank6_exact_atlas_2026-10-28_verify.py). The preceding rank-seven result is retained only as historical context. **Global proved range unchanged: 40<=tau_5<=44.**


## High-center exact rank-five reduction (2026-10-28)

**[NEW — EXACT FINITE CERTIFICATE; TYPE-E CONSEQUENCE CONDITIONAL ON UPSTREAM HIGH-CENTER INPUTS]** The rounded 17-vector signed Gram matrix now has **rank at most five**, improving the earlier rank-six ceiling. A universal exact atlas lemma shows that an integer symmetric matrix of order at least 17, diagonal 2 and off-diagonal 0 or ±1, cannot have rank exactly six while lying within squared Frobenius distance **<1/16** of a PSD rank-five matrix. The proof enumerates 156 six-vertex supports, 4,562 switching-normalized signings, 246 rationally eligible six-bases, 10,956 Schur columns, 3,010 seven-block survivors, and 14,404 eight-block-compatible pairs; the maximum exact extension-compatibility clique is **10**, whereas 11 outside vertices would be necessary.

Under the retained high-center rounding estimate, `||2Ghat-2G||_F^2 < 158205281/3368750000 < 1/16`, the previous rank-six ceiling therefore becomes `rank(Ghat)<=5`. Modulo two, the unsigned support adjacency has **binary rank at most four**, forcing at least one pair of nonadjacent false twins among its 17 vertices. The finite calculation uses exact integer characteristic polynomials, rational sign-variation root counts, integer Schur complements and independently checked clique search.

See [proof](research/tau5_typeE_high_center_rank5_exact_clique_2026-10-28.md) and [exact verifier](research/tau5_typeE_high_center_rank5_exact_clique_2026-10-28_verify.py). **[OPEN]** The rounded matrix is not yet known PSD; the low-center Type-E branch and other graph cases remain open. **Global proved range remains 40<=tau_5<=44.**


## High-center PSD rigidity and exact D5 rounded labeling (2026-10-28)

**[NEW — EXACT FINITE CERTIFICATE; APPLICATION CONDITIONAL ON HIGH-CENTER GEOMETRY]** An independent integral star-complement enumeration proves that any symmetric integer matrix of order at least 13 with diagonal 2, off-diagonal 0 or ±1, and rank at most five must be **positive semidefinite of rank exactly five**. Exact maximum sizes for ranks 1–4 are 1, 3, 6, and 12; an **indefinite** rank-five matrix has at most 10 vertices. This uses 24 switching-normalized rank-four signings and 220 rank-five signings (164 nonsingular indefinite bases), with maximum outside-column cliques 8 and 5, respectively.

Combining this universal lemma with the preceding high-center rank-five reduction proves that the **rounded** 17-line Gram is PSD and belongs to the **D5 root system** by the standard ADE classification: rank-five A5 has only 15 root lines, reducible types at most 13, and D5 has 20. This is a justified D5 labeling for the rounded subsystem, **not** for the unrounded vectors and not a uniqueness claim about optimal projective packings.

The 17 rounded D5 lines have **84–87 high-correlation edges**, center degree `k_I in {10,11,12}`, and at least 74/73/72 high isolated-isolated pairings in those respective branches. Their 5D frame operator has the sharper exact spectral gap `F_17 >= 2I_5`. These give concrete inputs for the next Q-kernel perturbation and second-order stability analysis. **Type E remains open. Global proved range remains 40<=tau_5<=44.**

See [proof and limitations](research/tau5_typeE_high_center_PSD_D5_root_rigidity_2026-10-28.md) and [exact integer verifier](research/tau5_typeE_high_center_PSD_D5_root_rigidity_2026-10-28_verify.py).


## High-center D5 Q-kernels and exact Gram stability (2026-10-28)

**[NEW — EXACT ALGEBRA, TYPE-E APPLICATION CONDITIONAL]** For any 17 of the 20 D5 root lines, the traceless-tensor Q matrix has **rank 14 (nullity 3)** if the three omitted lines belong to distinct coordinate supports, or **rank 13 (nullity 4)** if both signs of one support are omitted. An independent exact/modular enumeration of all 1,140 omitted triples gives 960 and 180 cases respectively. All Q-kernel relations are explicitly weighted-degree relations on the seven or eight coordinate supports retaining both D5 signs.

The 17-line rounded D5 frame has the **sharp spectral bound `F_17>=2I_5`**, since the three missing unit roots have a Gram operator norm at most 2. Combining this with the retained `||G-Ghat||_F<1/9` shows the **true** 17-vector Gram has rank exactly five, nonzero eigenvalues `>17/9`, and its 12-dimensional kernel is close to the rounded kernel: projections of rounded-kernel vectors onto the true range have norm `<||w||/17`; projections of true-kernel vectors onto the rounded range have norm `<||u||/18`. These are quantitative stability bounds, not a Type-E exclusion.

See [derivation](research/tau5_typeE_high_center_D5_Qkernels_2026-10-28.md) and [exact verifier](research/tau5_typeE_high_center_D5_Qkernels_2026-10-28_verify.py). The rounded Q relations have **not** been transferred as exact relations to the true Type-E vectors. **Global proved range remains 40<=tau_5<=44.**


## Exact 17-line D5 flexibility theorem (2026-10-28)

**[PROVED EXACTLY — D5 TEMPLATE; CONDITIONAL TYPE-E RELEVANCE]** Every 17-line subset of the standard 20 projective D5 root lines admits a **noncongruent finite deformation preserving coherence <=1/2**. The 1140 omitted triples form seven Weyl orbits (sizes 120,60,160,40,40,480,240). Explicit sparse integer velocities and 952 exact quartic Bernstein positivity certificates prove the claim on the whole parameter interval 0<=t<=1/10; no numerical LP or floating-point eigenvalue decisions enter the final certificate.

**Research consequence:** Full-D5 infinitesimal rigidity does **not** pass automatically to the rounded high-center 17-line subsystem. The remaining four F3 directions and their six exceptional pairings are indispensable for any rigidity-based Type-E contradiction. This is a negative result for a tempting shortcut, **not** an elimination of Type E.

[Full theorem and witnesses](research/tau5_typeE_D5_17line_flex_2026-10-28.md) · [Standalone exact verifier](research/tau5_typeE_D5_17line_flex_2026-10-28_verify.py).

**[OPEN]** Type E high/low center, C, D, generic e>=27, non-isolated branches. **Global proved range unchanged: 40<=tau_5<=44.**


## High-center Type E: eight-endpoint D5 extension obstruction (2026-10-28)

**[NEW EXACT DERIVATION; CONDITIONAL BRANCH EXCLUSION]** The Type-E high-center branch `s>=7` is impossible **provided** the previously retained high-center harmonic/mass resource, quantization, rounded-Gram error `<1/9`, and rank-five PSD/D5 finite classification hold. The new proof aligns the true 17-vector frame to the rounded D5 frame with Frobenius error `<2/17<1/8`. Each of the **eight F3 endpoints** then produces a rounded integer correlation column. Exact three-root relations (rank 12 for every 17-line D5 subset) force the column to lie in the D5 frame's column space. A discrete norm-gap theorem restricts each endpoint to a neighborhood of one of the **six signed omitted roots**. Eight endpoints cannot occupy six signed neighborhoods without violating the kissing inequality. The seven-orbit integer verifier passed; it also classifies all 49/51 feasible discrete extension patterns.

**[CONDITIONAL / AUDIT REQUIRED]** This does **not** independently re-prove the upstream mass/harmonic/rounding/D5 certificates and is not a global Type-E elimination. The **low-center branch `s<7` remains open**, as do Types C,D, generic `e>=27`, and non-isolated cases. Retain `M(F3)<=89`, matching `M(P)>=S/2-28/3`, and `A<=383/504`. **Global proved range remains `40<=tau_5<=44`.**

[Full proof](research/tau5_typeE_high_center_core_extension_2026-10-28.md) | [Exact integer verifier](research/tau5_typeE_high_center_core_extension_2026-10-28_verify.py).


## Low-center near-seven exclusion via sixteen-line D5 rigidity (2026-10-28)

**[NEW EXACT ALGEBRA AND FINITE CERTIFICATES; CONDITIONAL TYPE-E EXCLUSION]** The center-harmonic/quantization polynomial extends the near-integrality resource to the *low-center* strip \(209/30\le s\le7\), with \(s=\sum_{w\ne v}(v\cdot w)^2\). On this strip, the noncenter nondeep slack \(R=N-N_0\) and isolated-edge midpoint energy \(x\) satisfy \(D_I+R+g_-(7-s)\le5/64\), where \(g_-(d)=7d(84d^3+28d^2-151d+5)/16\ge0\). Consequently \(x<1/2500\), \(R\le5/64\), and the sixteen isolated projected directions have a half-integral rounded Gram within Frobenius distance \(1/13\).

**[NEW FINITE CHECK]** Exhaustive exact enumeration of 4,096 maximal rank-six sixteen-vertex Schur extensions gives one nonzero characteristic polynomial, all six roots \(>1/2\), excluding rounded rank six under the geometric proximity bound. Together with the retained seven-basis and PSD atlases, the rounded sixteen lines are a \(D_5\) subsystem. All 4,845 omitted-four-line subsets form 17 Weyl orbits; three-term integer root relations span the eleven-dimensional kernel, and exactly eight signed norm-two extensions are possible. A new separate center rounding estimate brings the isolated center and all eight \(F_3\) endpoints within eight omitted signed-root neighborhoods. Nine unit vectors cannot occupy eight neighborhoods under the kissing constraint. Thus **\(209/30\le s\le7\) is excluded conditionally**. Together with the earlier conditional \(s\ge7\) exclusion, **surviving Type E requires \(s<209/30\)**.

[Full proof](research/tau5_typeE_low_center_near7_D5_extension_2026-10-28.md) · [Exact algebra/17-orbit verifier](research/tau5_typeE_low_center_near7_2026-10-28_verify.py) · [4096-clique exact atlas verifier](research/tau5_typeE_low_center_16rank6_atlas_2026-10-28_verify.py).

**[OPEN]** The low-center range \(s<209/30\) remains, as do Types C and D, generic \(e\ge27\), non-isolated cases, and sparse classification without \(\delta(G)\ge1\). The global proved range remains **\(40\le\tau_5\le44\)**. Upstream Type-E mass and finite-atlas completeness are retained inputs; this result is not an unconditional \(\tau_5=40\) proof.


## Residual Type-E center bracket and Q-floor (2026-10-28)

**[NEW EXACT ALGEBRA; CONDITIONAL TYPE E]** The isolated-center harmonic resource and capped-simplex quantization give an algebraic lower bound s >= sigma=5.827662491235... for the center second moment. This lower bracket does not rely on signed-Gram atlases. Combining it with the **previously conditional** near-seven exclusion s>=209/30 confines the remaining Type-E branch to sigma<=s<209/30. The retained directional-frame/KKT inequality then strengthens the conditional projected squared-correlation floor to Q>=28.395623511729..., with 184-safe floors 26.5479672617 (P1/P3) and 26.6143735117 (P2). All new arithmetic was checked with exact rationals. This does not eliminate Type E or independently certify the upstream finite atlases.

[Derivation](research/tau5_typeE_low_center_bracket_Q_2026-10-28.md) · [Verifier](research/tau5_typeE_low_center_bracket_Q_2026-10-28_verify.py). **Global proved range remains 40<=tau_5<=44.**


## Analytic D5 17-line Q-kernel decomposition (2026-10-28)

**[PROVED EXACTLY — STANDALONE D5]** For any subset of D_n projective root lines, if S is the set of represented coordinate supports and D is the set of supports retaining both signs, then `rank(Q)=|S|+rank(P B_D)`, where `B_D` is the unsigned support incidence matrix and `P` projects off the all-ones diagonal. This gives an analytic proof of the 17-line D5 Q-rank dichotomy: rank 14/nullity 3 for 960 omitted-triple patterns and rank 13/nullity 4 for 180 patterns.

Every 17-line D5 subset contains **local eight-line Q-kernel relations** from alternating four-cycles of doubly represented supports. A complete exact 165-support-graph check shows these cycles span a kernel subspace of dimension 2 (seven doubled supports) or 3 (eight doubled supports); one additional global equal-degree relation completes the Q-kernel. This replaces a large root-vector rank enumeration with a structural incidence proof. **[CONDITIONAL TYPE-E RELEVANCE]** Application requires the previously conditional rounded D5 labeling. It does not eliminate the residual Type-E branch or change `40<=tau_5<=44`.

[Analytic derivation](research/tau5_D5_17line_Qkernel_sparse_2026-10-28.md) · [Exact verifier](research/tau5_D5_17line_Qkernel_sparse_2026-10-28_verify.py).


## Exact 16-line D5 Q-rank persistence under quadratic perturbations (2026-10-28)

**[NEW — PROVED EXACTLY, standalone]** For unit D5 root-line columns x_i and projected columns y_i with ||y_i||²=1-a_i, the exact identity
`||Q(y_i)-Q(x_i)||_F²=(2-a_i)||y_i-x_i||²-(1/2)||y_i-x_i||⁴+(3/10)a_i²`
gives `||T_Y-T_X||_op²<=2 epsilon²+(3/10)b²`, where `epsilon=||Y-X||_F` and `b=sum a_i`. The exact 16-line Q spectral atlas has `lambda_min^+=(13-sqrt(149))/20>31/800`. Moreover the sharp unit-ball Lipschitz bound `||T_Y-T_X||_op <= (4/sqrt(5))*epsilon` proves the **stronger result that epsilon<=1/10 ALONE forces rank(T_Y)>=rank(T_X)** for every sixteen-line D5 subset, with no radial-energy assumption. The previous 0.099589 threshold came from the unnecessarily weak `2 epsilon` estimate. When b<1/2500, the quadratic identity even permits epsilon<=7/50=0.14 for rank persistence.

**[CONDITIONAL Type E]** In the already conditionally excluded near-seven branch, the retained bounds `epsilon<1/10` and `b<1/2500` strengthen this to `sigma_rank(T_X)(T_Y)>57/1000`. For rank-14 rounded templates this gives an explicit fourth-moment coercivity inequality. **No new Type-E interval is excluded**; the residual low-center branch still lacks a uniform rounded-D5 certificate. The global proved range remains **40<=tau_5<=44**.

[Derivation](research/tau5_D5_Q_rank_persistence_sharp_2026-10-28.md) · [Exact 4,845-subset verifier](research/tau5_D5_Q_rank_persistence_sharp_2026-10-28_verify.py).


## Sparse-eight D5 Q-kernel incidence bridge (2026-10-28)

**[PROVED EXACTLY — standalone D5 algebra and finite combinatorics]** Every 16-line D5 subset contains at least one Q-kernel relation on exactly eight root lines; every 17-line subset contains at least three. The shortest relations are either alternating four-cycles (15 patterns) or positive triangle-plus-complementary-edge tight frames (10 patterns). Crucially, 240 of the 4,845 sixteen-line subsets have **no** four-cycle but retain a positive eight-line relation. The full 20-line Q-Gram has positive eigenvalues 3/2 (fourfold) and 1 (tenfold), with an explicit minimum-norm right inverse.

**[CONDITIONAL TYPE-E APPLICATION]** If the 16 isolated projected edges admit a rigorously justified D5 labeling, the positive eight-line relation yields an exact squared-correlation identity on 28 pairings, all contained in the 184 **safe** Walsh blocks. This bypasses the six exceptional F3-core pairings but does **not** yet yield an upper-bound contradiction or eliminate Type E. Upstream geometric rounding and alignment certificates were not independently recertified. [Derivation](research/tau5_D5_sparse8_Q_incidence_2026-10-28.md) · [exact verifier](research/tau5_D5_sparse8_Q_incidence_2026-10-28_verify.py). **Global proved range remains 40<=tau_5<=44.**


## F3 double-pattern five-block Walsh/SOS obstruction (2026-10-28)

**[PROVED EXACTLY — under the Type-E F3 deep-edge and endpoint hypotheses]** Both double-pattern perfect matchings of the ten-edge F3 graph force a strict signed Walsh-mixing inequality. After switching and relabeling the four matching pairs as hubs 0,3 and leaves 1,2, write c_ij=m_i.w_j+w_i.m_j and T=c_01-c_02-c_31+c_32. The six deep contacts and the missing leaf-leaf safe pairing give an **exact nonnegative-remainder identity**

    -T-1/4-|c_12|/2
      = ||v_0+v_3+(v_1+v_2)/2||²
        + (1/2-K_12-|c_12|)/2 + Delta > 0,

where v_i=(m_i,w_i), K_ij=v_i.v_j and Delta is the sum of the six positive deep-contact slacks. Hence the four hub-leaf mixed terms have squared sum **>1/64**, without any D5 labeling or SDP. For the all-singleton matching, the six signed mixed terms have squared sum **>1/6**. Consequently **every F3 perfect matching, including the mass-selected one**, has a graph-switched six-pair Walsh squared-energy sum **>1/64**. A standalone P2 midpoint floor C>1/128 follows but is weaker than the retained C>=17/250.

**[OPEN]** The same-sign mixed terms here cannot be identified with the earlier active-sign q_ij; a quantitative transfer to Delsarte nondeep slack or the 184-safe-pair Q bound is still needed. No Type-E elimination. [Full derivation](research/tau5_typeE_F3_double_matching_Walsh_SOS_2026-10-28.md) · [exact verifier](research/tau5_typeE_F3_double_matching_Walsh_SOS_2026-10-28_verify.py). **Global proved range remains 40<=tau_5<=44.**


## Historical F3 double-matching stress (sharpness claim corrected 2026-11-01) and deep-edge Q cap (2026-10-28)

**[PROVED EXACTLY — STANDALONE F3 CORE]** The 2026-10-28 note claimed both double-pattern F3 matchings have sharp midpoint-energy infimum
\(C>1-\sqrt{\sqrt3-3/4}=0.0090152334324824\ldots\).
An explicit rank-five PSD stress, rank-three boundary witness, unique equality Gram, strict 3D perturbation and quantitative spectral-gap identity are given in
[the proof](research/tau5_typeE_F3_double_matching_exact_sharp_2026-10-28.md)
and [the exact SymPy verifier](research/tau5_typeE_F3_double_matching_exact_sharp_2026-10-28_verify.py).
Together with the prior sharp all-singleton bound, this completes the **sharp matching-uniform local F3 energy floor**.
Conditional on the retained at-most-three-active core theorem, the uniform raw-excess slack improves to \(>0.00120781225890586\).

**[PROVED EXACTLY — USING RETAINED TYPE-E ENERGY CEILING]** Every selected deep edge has \(a_i=\|m_i\|^2<1/4\).
The sharp convex envelope for \(\sum a_i^2\) improves the universal twenty-line Q-frame squared-correlation floor from
\(17456771/635040\) to **\(8790283/317520=27.6841868228773\ldots\)**, a gain of \(131/672\).
An exact six-exception decomposition gives a label-free 184-safe squared-correlation floor
\(64520136179/2520473760\), with additional nonnegative variance/defect terms.
See [the derivation](research/tau5_typeE_deep_edge_cap_Q_floor_2026-10-28.md)
and [exact rational verifier](research/tau5_typeE_deep_edge_cap_Q_floor_2026-10-28_verify.py).
This universal scalar floor is weaker than separately retained center-sensitive conditional estimates.

**[OPEN]** Neither result eliminates Type E or proves \(\tau_5=40\).
The global proved range remains **\(40\le\tau_5\le44\)**. All earlier graph-classification qualifications and unresolved branches remain.


## Residual Type-E center quantization Q-floor (2026-10-28)

**[NEW EXACT ALGEBRA — CONDITIONAL TYPE E]** Retaining the 40 isolated-center nondeep contact quantization penalty in the mass/harmonic resource eliminates the minimizer of the previous residual-center Q relaxation. A three-region rational monotonicity certificate strengthens the projected squared-correlation floor from 28.395623511729... to **Q > 709911/25000 = 28.39644**. Under the separately retained six-core caps, the 184-safe-pair floors become **>26.54878375** (P1/P3) and **>26.61519** (P2). An independent exact paired-center identity additionally couples the center quantization penalty to the midpoint-direction energy B_v, suggesting a future two-variable KKT improvement.

[Exact derivation](research/tau5_typeE_residual_center_quantization_2026-10-28.md) · [Rational verifier](research/tau5_typeE_residual_center_quantization_2026-10-28_verify.py).

**[RETAINED, NOT REPROVED]** Type-E mass/harmonic inputs, conditional finite-atlas exclusion s>=209/30, and previous L'(x)>27/56 certificate. **[OPEN]** No Type-E contradiction; Types C/D, generic e>=27, and non-isolated branches remain. Global proved range **40<=tau_5<=44**.


## Paired-center/frame joint stability (2026-10-29)

**[NEW EXACT ALGEBRA — CONDITIONAL TYPE E]** Jointly retaining the paired-center quantization bound \(N_0\ge n_2(s)-56B_v+(56/5)B_v^2\) and the *full* directional frame term \((5/8)(h+B_v)^2\) gives a quadratic coercivity inequality \(Q\ge J(x,s)+(29/40)B_v^2\). The exact relaxed critical point satisfies \(D(x_2)=2509/6400\), \(x_2\approx0.0020134422834\), and a rational certificate strengthens the conditional twenty-line correlation floor to **\(Q>283965067/10000000=28.3965067\)**. In the narrow strip \(x_2\le x\le1/250,\ 69/10\le s\le209/30\), a new quantitative stability estimate is \(Q\ge F(x_2,s_0)+(2/3)(x-x_2)+(1/10)(s_0-s)+(29/40)B_v^2\). Retained core caps imply 184-safe-pair floors **>26.54885045** (P1/P3) and **>26.6152567** (P2).

[Proof](research/tau5_typeE_paired_center_joint_stability_2026-10-29.md) · [Exact rational verifier](research/tau5_typeE_paired_center_joint_stability_2026-10-29_verify.py). **[RETAINED, NOT REPROVED]** Upstream mass/harmonic certificates, the conditional signed-Gram-atlas exclusion \(s\ge209/30\), and the old large-\(x\) monotonicity. **[OPEN]** No Type-E contradiction or global improvement; \(40\le\tau_5\le44\).


## Tensor-frame and 13+1+6 center-contact stability (2026-10-29)

**[PROVED EXACTLY — STANDALONE ALGEBRA; CONDITIONAL TYPE-E APPLICATION]** An exact five-dimensional frame-operator decomposition retains the transverse terms \(\|PTv\|^2+\frac12\|PTP-\beta P\|_F^2\). A new sorted capped-simplex identity gives a **linear** penalty for deviation of the twenty paired center-contact energies from the 13-at-\(1/2\), one-residual, six-zero pattern. On the critical strip, the retained harmonic/atlas certificates now imply
\[
Q\ge F(x_2,s_0)+\frac23(x-x_2)+\frac1{10}(s_0-s)
+\frac1{160}B_v+\frac{29}{40}B_v^2
+\|PTv\|^2+\frac12\|PTP-\beta P\|_F^2
+\frac1{480}\|\sigma-\sigma_*(s)\|_1.
\]
The new **linear** \(B_v\) coefficient and tensor/contact rigidity improve the earlier quadratic-only stability statement, but **do not increase** the conditional scalar floor \(Q>28.3965067\). The upstream mass/harmonic/conditional signed-Gram inputs are retained, not reverified. **[OPEN]** No Type-E contradiction. Global proved range remains \(40\le\tau_5\le44\).

[Proof](research/tau5_typeE_tensor_contact_stability_2026-10-29.md) · [Exact SymPy verifier](research/tau5_typeE_tensor_contact_stability_2026-10-29_verify.py).


## Sharp local center-contact quantization (2026-10-29)

**[PROVED EXACTLY — standalone capped-simplex theorem]** For the sorted 20 center-contact energies `y_i in [0,1/2]`, with sum `s=13/2+rho` and `1/4<=rho<1/2`, let `delta` be their L1 distance to the sorted `13 x 1/2, rho, 6 x 0` pattern. The concavity gap satisfies the **sharp local quadratic bound** `gap >= (1-2rho)*delta-delta^2`, with equality for every `0<=delta<=1/2-rho` in an explicit two-coordinate transfer family.

**[CONDITIONAL TYPE-E STABILITY]** On the retained critical rectangle `69/10<=s<=209/30`, the prior tensor-contact stability penalty `delta/480` improves to `max(delta/480, delta/240-delta^2/16)`. If `epsilon=Q-F_*<1/14400`, then `delta<=1/30-sqrt(1/900-16epsilon)=240epsilon+O(epsilon^2)`, improving the old first-order `480epsilon` control by a factor of two. The conditional numerical Q-floor does **not** change. This relies on previously retained upstream harmonic/mass/atlas certificates; **no Type-E exclusion**.

See [proof](research/tau5_typeE_sharp_local_contact_quantization_2026-10-29.md) and [exact checker](research/tau5_typeE_sharp_local_contact_quantization_2026-10-29_verify.py). **Global proved range remains 40<=tau_5<=44.**


## Paired-center midpoint concentration (2026-10-29)

**[PROVED EXACTLY — standalone lemma]** For the twenty paired center contacts, let B=sum_i(v.m_i)^2 and delta be the L1 distance of their sorted paired contact energies from the 13+1+6 capped-simplex pattern. If delta<=1/30 and B<=1/16, the first thirteen nearly saturated pairs carry at most (15/172)delta^2 of midpoint-direction energy. The harmonic remainder gains the positive term max(0,B-(15/172)delta^2)/60.

**[CONDITIONAL TYPE-E CONSEQUENCE]** On the retained critical rectangle, for epsilon=Q-F_* with 0<=epsilon<1/14400, this gives B<45epsilon (previously B<=160epsilon). The conditional scalar Q floor remains Q>28.3965067; no Type-E exclusion. The upstream mass/harmonic/signed-Gram/derivative certificates are retained, not independently recertified. **Global proved range remains 40<=tau_5<=44.**

[Proof](research/tau5_typeE_center_quantization_midpoint_mixing_2026-10-29.md) · [Exact rational verifier](research/tau5_typeE_center_quantization_midpoint_mixing_2026-10-29_verify.py).


## Three-zone center-contact coercivity (2026-10-29)

**[PROVED EXACTLY — standalone; CONDITIONAL Type E]** Partition the twenty paired center contacts into thirteen near-saturated pairs, one residual pair, and six low-contact pairs. An exact weighted midpoint-mixing inequality retains the residual weight $h=1/2-\rho-\delta/2$ and an additional $\rho B_T$ penalty on the six low pairs. Combining it with the earlier conditional tensor/harmonic certificates gives, for $\varepsilon=Q-F_*\in[0,1/57600]$,

$$
B_v\le \frac{8282195}{307536}\,\varepsilon<27\varepsilon,\qquad
B_H\le\frac{253500}{43}\varepsilon^2,\qquad
B_T<2\varepsilon\quad(\varepsilon>0).
$$

The asymptotic coefficient improves to $\limsup B_v/\varepsilon\le480/19$, compared with the previous 45 finite-range bound and 480/11 asymptotic coefficient. This improves **stability**, not the scalar Q-floor; the upstream mass/harmonic/conditional signed-Gram certificates were not independently recertified, and **Type E remains open**. [Exact proof](research/tau5_typeE_three_zone_center_coercivity_2026-10-29.md) · [Fraction verifier](research/tau5_typeE_three_zone_center_coercivity_2026-10-29_verify.py). **Global proved range unchanged: 40<=tau_5<=44.**


## Finite-range optimal linear midpoint-direction coercivity (2026-10-29)

**[PROVED EXACT ALGEBRA; CONDITIONAL TYPE-E CONSEQUENCE]** A sharper combination of the exact three-zone center-contact inequality and the previously retained tensor/harmonic inequality upgrades the coefficient `480/19` from an asymptotic limsup to a **uniform finite-range bound**. For `0<=epsilon=Q-F_*<=1/57600`, write `B_v=sum_i(v.m_i)^2`, `delta` for the L1 center-contact distribution deviation, `V_tensor` for the two nonnegative frame anisotropy terms, and `V_4=2(sum p_i^4-B_v^2/20)>=0`. Then

```
epsilon >= (19/480)B_v+(29/40)B_v^2
           +(553/247680)delta+V_tensor+V_4.
B_v <= (480/19)epsilon,
B_v <= 2epsilon/(19/480+sqrt((19/480)^2+(29/10)epsilon)).
```

At the endpoint `epsilon=1/57600`, the nonlinear upper bound gives `B_v/epsilon<=25.06341`, improving the previous finite-range coefficient `27`. The proof is exact rational algebra; **the Type-E application retains earlier harmonic, signed-Gram, and critical-rectangle certificates without re-auditing them**. No positive epsilon gap and no Type-E elimination. [Proof](research/tau5_typeE_finite_range_optimal_linear_B_2026-10-29.md) · [Exact verifier](research/tau5_typeE_finite_range_optimal_linear_B_2026-10-29_verify.py). Global proved range remains `40<=tau_5<=44`.


## Exact F3 double-pattern leaf-concentration obstruction (2026-10-29)

**[PROVED EXACTLY — STANDALONE F3]** For double-pattern matching P1=02|14|36|57, with leaf B=14 and the other pairs A=02,C=36,D=57, put a_i=||m_i||² and R=sqrt(a_A+a_C+a_D). An exact four-contact Gram identity and a two-deep/two-safe Walsh inequality give

\[
(2+2R)\sqrt{a_B}+\sqrt{7R}+\frac32 R\ge\frac12.
\]

Thus **a_B<=1/100 implies a_A+a_C+a_D>1/8100**. By F3 matching automorphisms the same holds for the other leaf and the equivalent double-pattern matching P3. In the weak-contact boundary system, if the other three midpoint vectors vanish, **a_B>=1/12**; a rank-three exact equality witness establishes sharpness for that *weak* system. With strict deep edges the other three midpoints cannot all vanish, by an exact frustration identity.

This rules out **one incidence subcase** of the a_i<1/4 fourth-moment cap-envelope extremizers (the residual 5/504 placed on a core leaf with the other three core energies zero). It **does not** exclude hub-cap patterns, improve the global Q floor, or eliminate Type E. [Proof](research/tau5_typeE_F3_leaf_concentration_obstruction_2026-10-29.md) · [exact SymPy checker](research/tau5_typeE_F3_leaf_concentration_obstruction_2026-10-29_verify.py). All prior mass/harmonic/atlas inputs remain retained, not independently recertified. **Global range unchanged: 40<=tau_5<=44.**


## 2026-10-29 — exact local F3 near-cap adversarial certificates (all twelve patterns)

**[PROVED EXACTLY — finite rational witnesses]** For each of the three F3 perfect matchings and each of its four possible distinguished small edges, eight rational unit vectors in R5 realize the *exact* strict ten-edge F3 deep graph: all ten prescribed edges have dot product < -1/2 and all eighteen nonedges lie strictly between -1/2 and 1/2. Three matched midpoint energies lie in (0.249998,0.25), the fourth in (0.00992,0.00993), with 0.7599 < A_core < 383/504 and U_core=sum a_i^2 > U* - 1/600000 > 99.999% of the capped-simplex envelope U*=47653/254016. All 12 updated ultra-near-cap JSON certificates were independently checked using exact BigInt rational arithmetic after fetching from GitHub. [Research note](research/tau5_typeE_F3_near_cap_all_12_exact_2026-10-29.md) · [witness data](research/tau5_typeE_F3_all_12_near_cap_witnesses_2026-10-29.json) · [exact verifier](research/tau5_typeE_F3_all_12_near_cap_exact_verifier_2026-10-29.py).

**[LIMITATION / RESEARCH DECISION]** This is a negative result for *large F3-only* cap-envelope penalties, not a Type-E construction or contradiction. The sixteen additional deep edges, isolated center, 184 safe Walsh blocks and global Q-frame constraints were not imposed. A uniform F3-only improvement of U* by >=1/600000 is impossible over A_core<=383/504; a smaller penalty is not excluded. Focus on global cross-pair/frame incompatibility. Upstream harmonic and signed-Gram certificates remain conditional. **Global proved range unchanged: 40<=tau_5<=44.**


## D5 sixteen-line complement/frame anisotropy theorem (2026-10-29)

**[PROVED EXACTLY — standalone D5/frame algebra]** Any sixteen of the twenty projective D5 roots leave a four-root complement of rank 4 (4015 cases) or rank 3 (830 cases). The missing-root orthogonal subspace has dimension `k=1` or `k=2`. If the sixteen isolated projected Type-E directions admit an aligned D5 labeling with weighted angular discrepancy `eta²=sum_I (1-a_i)||y_i-r_i||²`, isolated midpoint energy `x=sum_I a_i`, and total midpoint energy `A=sum a_i`, then the *full twenty-vector* frame variance obeys

`V=||sum z_i z_i^T-(4-A/5)I||_F² >= [5k/(5-k)]([(sqrt(4-x)-eta)_+²-(4-A/5)]_+)².`

The global squared-correlation sum gains the positive term `V/2`. In the radial case `eta=0`, the variance gap is `[5k/(5-k)](A/5-x)_+²`, **regardless of the four core directions**. At the illustrative limiting parameters `A=383/504,x=1/250`, this gives an extra Q penalty of at least 0.013687 (k=1) or 0.036499 (k=2). An exact robust example: `A>=1/2,x<=1/250,eta<=1/100` implies `V>=10621081/3125000000>0.00339`.

**[CONDITIONAL Type E]** No D5 alignment is proved in the residual low-center branch, so these gains cannot yet be inserted into the unconditional Type-E floor. This is a quantitative target for geometric rounding, not a Type-E elimination. [Proof](research/tau5_D5_sixteen_complement_frame_gap_2026-10-29.md) · [exact verifier](research/tau5_D5_sixteen_complement_frame_gap_2026-10-29_verify.py). **Global proved range remains 40<=tau_5<=44.**


## Label-free rank-four frame completion theorem (2026-10-29)

**[PROVED EXACTLY — standalone linear algebra; necessary for the retained Type-E 16+4 decomposition]** Let S=sum of the sixteen isolated projected rank-one matrices z_i z_i^T, C=sum of the four F3 projected rank-one matrices, A=sum ||m_i||^2, x=sum_I ||m_i||^2, mu=4-A/5, and V=||S+C-mu I||_F^2. Because C is PSD of rank at most four, if s1>=...>=s5 are the eigenvalues of S, an **exact optimal** label-free lower bound is V>=Phi(S,4-A+x), where Phi is the water-filling completion formula. In particular,

    V >= (5/4)*(lambda_max(S)-(4-A/5))^2.

Hence the twenty-vector projected squared-correlation sum satisfies

    Q >= 30-3A+A^2/10-(1/2)sum a_i^2
         +(5/8)*(lambda_max(S)-(4-A/5))^2.

No D5 labeling, rounding, or core-direction assumption is needed. The coefficient 5/4 is sharp for abstract rank-four PSD completions; the full water-filling formula can be strictly stronger. **[OPEN]** No uniform positive spectral-pinning gap has been established from the 184 safe Walsh blocks, so this is not a Type-E elimination or improved scalar Q floor. [Proof](research/tau5_typeE_label_free_rank4_frame_completion_2026-10-29.md) · [exact verifier](research/tau5_typeE_label_free_rank4_frame_completion_2026-10-29_verify.py). Earlier upstream mass/harmonic/atlas certificates are retained, not independently recertified. **Global proved range unchanged: 40<=tau_5<=44.**


## Norm-aware rank-four completion and core-dispersion bridge (2026-10-29)

**[PROVED EXACTLY — standalone matrix algebra; Type-E application conditional on retained 16+4 matching decomposition]** The preceding rank-four PSD frame completion bound is sharpened by retaining the **four individual F3 core column norms** w_j=1-a_j. Schur-Horn yields an exact four-variable convex quadratic completion over eigenvalues lambda majorizing w. A new SOS identity for the four-column core C and the sixteen-column isolated frame S proves

    ||C-(c/4)(I-P)||_F^2
      = sum_j(w_j-c/4)^2 + 2 sum_{j<k}(q_j.q_k)^2
        + (c/2)sum_j(p.q_j)^2,

where c=sum w_j, p is a top eigenvector of S, P=pp^T. With mu=(tr S+c)/5, S0=mu P+(mu-c/4)(I-P), sigma=||S-S0||_F and V=||S+C-mu I||_F^2, this implies **sqrt(V)+sigma>=sqrt(sum_j(w_j-c/4)^2)**. A rational abstract cap-boundary example has the old rank-four completion gap V=0 but the new fixed-norm minimum V=14641/338688, yielding an extra Q penalty 14641/677376 (~0.0216143). **This is not a uniform Type-E gap or a code realization.** The remaining objective is to control sigma via the 184 safe Walsh blocks or exploit the retained core-core terms. Full proof: [norm-aware completion](research/tau5_typeE_core_norm_spectral_majorization_2026-10-29.md); [exact Fraction verifier](research/tau5_typeE_core_norm_spectral_majorization_2026-10-29_verify.py). Upstream certificates not recertified. Global proved range remains **40<=tau_5<=44**.


## Exact cap L1 stability and outside-16 spectral improvement (2026-10-29)

**[PROVED EXACTLY — algebra/4D polynomial; Type-E use conditional on retained inputs]** The existing capped Q-frame floor L=8790283/317520 now has a quantitative L1 stability refinement: if A<=B=383/504, delta is the L1 distance of the sorted twenty midpoint energies to their capped filling vector at total A, and V is full projected-frame variance, then

    Q>=L+(57/20)(B-A)+delta^2/40+V/2.

The 16+4 midpoint split adds the exact penalty x(A-3/4-x) when 3/4<=A<=B and 0<=x<=A-3/4. Separately, the 16 isolated projected vectors under the retained raw projective-safety and energy hypotheses satisfy **lambda_min(S)>9/160**, improving the earlier >1/18 certificate. The corresponding 184-safe Walsh squared-slack bound strengthens to **H_184>(9/320)(A+A_C)** when A>0. The new 9/160 certificate is a strict positive rational 4D Gegenbauer/Schur-convex comparison.

See [proof](research/tau5_typeE_cap_stability_outside16_gap_2026-10-29.md) and [exact Fraction verifier](research/tau5_typeE_cap_stability_outside16_gap_2026-10-29_verify.py). **[OPEN]** No Type-E contradiction or global bound improvement; all previously listed open branches remain open. Global proved range **40<=tau_5<=44**.


## Universal 21-line quartic defect improvement (2026-10-29)

**[PROVED EXACTLY — standalone]** For any 21 unit projective representatives in R^5, with s_ij=(u_i.u_j)^2, the normalized positive quartic defect P=sum_{i<j}[s_ij(s_ij-1/4)]_+ satisfies **P>1/61**, improving the earlier exact P>1/64. The proof combines the positive degree-four harmonic kernel, exact convex two-well rounding with a two-branch negative-defect envelope, the Q-Gram Gershgorin bound, and a finite integer-degree/Huber certificate with eight strict rational/surd comparisons. No D5 labeling or generic SDP is required.

**[CONDITIONAL TYPE E]** Under the retained isolated-center 16+4 matching and six raw exceptions, the exact raw-quartic bridge is P_raw > 81/15616-(5/4)A-(9/16)A_C. This is weak at the retained Type-E energy ceiling and **does not** eliminate Type E or improve the strongest conditional A bounds. The normalized quartic P and raw/homogeneous defects must not be conflated.

See [proof](research/tau5_21line_quartic_gap_1over61_2026-10-29.md) and [exact verifier](research/tau5_21line_quartic_gap_1over61_2026-10-29_verify.py). **[OPEN]** Type E, C, D, generic e>=27, and non-isolated branches; global proved range remains 40<=tau_5<=44.


## Universal 21-line quartic defect strengthened to P > 1/58 (2026-10-29)

**[PROVED EXACTLY — standalone]** For any 21 unit vectors in \(\mathbb R^5\), \(P=\sum_{i<j}[(u_i\cdot u_j)^2((u_i\cdot u_j)^2-1/4)]_+>1/58\), improving the prior exact \(P>1/61\). The improvement uses the frame/Bessel estimate \(\sum_i(u_i^T\Delta u_i)^2\le(21/5+\sqrt{4V/5})V\), where \(\Delta=\sum_i u_iu_i^T-(21/5)I\), \(V=\operatorname{tr}\Delta^2\), together with a **signed Huber dual** retaining the exact signed degree-rounding error. The proof reduces to eight strictly positive rational/surd comparisons, checked with exact Fraction arithmetic and integer-square-root intervals. [Full proof](research/tau5_21line_quartic_gap_1over58_2026-10-29.md) · [exact verifier](research/tau5_21line_quartic_gap_1over58_2026-10-29_verify.py).

**[CONDITIONAL TYPE E]** The previously retained normalization bridge becomes \(P_{\rm raw}>81/14848-(5/4)A-(9/16)A_C\); this remains weak at \(A\le383/504\) and is **not** a Type-E elimination. Upstream graph/mass/harmonic/signed-Gram certificates were not recertified. Type E, C, D, generic \(e\ge27\), and non-isolated branches remain open. **Global proved range unchanged: \(40\le\tau_5\le44\).**


## Weighted D5 Q-frame and conditional cap-gap (2026-10-29)

**[PROVED EXACTLY — standalone D5 algebra; CONDITIONAL Type E]** The existing unweighted D5 Q-Gram spectrum `(3/2)^4,1^10,0^6` extends to arbitrary radial weights `w_i=1-a_i>=3/4`: all 14 positive weighted eigenvalues lie in `[9/16,3/2]`, and the six-dimensional kernel is the inverse-weighted span of the global relation and five explicit four-cycle relations. For exact D5-aligned directions, `Q=30-3A+J_a/4` and `V=U-A^2/5+J_a/2`, with `J_a` the midpoint-energy products on the 120 nonorthogonal D5 line pairs. At the cap `A=383/504` and concentrated energy pattern, `V>=11447/158760`, `Q>=4657/168`, both sharp in the aligned template. A robust angular-error and capped-energy stability inequality, plus a quantitative six-kernel perturbation bound, are proved in [the note](research/tau5_D5_weighted_Q_spectrum_and_cap_gap_2026-10-29.md) and checked by [the exact verifier](research/tau5_D5_weighted_Q_spectrum_and_cap_gap_2026-10-29_verify.py).

**[OPEN]** No D5 alignment has been certified in the residual low-center Type-E branch; this is not an improvement over the stronger retained conditional center-sensitive Q-floor and does not eliminate Type E. Global proved range remains **40<=tau_5<=44**.


## 64 isolated-core safe-Walsh / frame bridge (2026-10-29)

**[PROVED EXACTLY — standalone, under two-sided safe endpoint blocks]** For the 16+4 Type-E edge split, with core midpoint energy y, core fourth energy U_C, total A, and projected frame variance V, the 64 isolated-core safe-block square-slack H64 satisfies

    H64 >= y*(1-A/5+y-sqrt(4V/5)) - U_C.

For y>0 this yields an exact *quadratic* frame-variance penalty V >= (5/(4*y*y))*[y*(1-A/5+y)-U_C-H64]_+². It is label-free and does not assume D5 alignment. The capped midpoint-energy L1 stability coefficient also improves from 1/20 to 5/64, with an additional local linear stability regime near A=383/504. These are conditional Type-E tools, **not a contradiction**, and do not replace the stronger 2026-10-28 conditional mass/harmonic bounds. See [proof](research/tau5_typeE_64cross_Walsh_frame_bridge_2026-10-29.md) and [exact verifier](research/tau5_typeE_64cross_Walsh_frame_bridge_2026-10-29_verify.py).

**OPEN:** obtain a sufficiently strong upper bound on H64 or H184 to activate the quadratic penalty. The global proved range remains **40<=tau_5<=44**.


## Exact Type-E quantitative midpoint floor (2026-10-29)

**[PROVED EXACTLY under retained Type-E and universal quartic inputs]** The six F3 core pairings have a two-safe-contacts-of-common-sign-product property, implying |z_i·z_j| <= 1/2+sqrt(a_i a_j). Combining this finite incidence fact, the 184 safe blocks, five or six deep core cross-pairings, the isolated center, and the previously certified universal 21-line quartic theorem P>1/58 with a 5D frame-eigenvalue estimate yields **A=sum||m_i||² > 1/98**. The final contradiction is an exact positive rational margin 2018010242038857/48327369604912160000. This is a quantitative exclusion of the zero-midpoint neighborhood, **not** a Type-E exclusion: the retained cap remains A<=383/504, and the global range remains 40<=tau_5<=44. The upstream graph, mass and universal-quartic proof dependencies remain separately labeled. See [proof](research/tau5_typeE_six_core_frame_quartic_midpoint_floor_2026-10-29.md) and [exact verifier](research/tau5_typeE_six_core_frame_quartic_midpoint_floor_2026-10-29_verify.py).


## Sharpened Type-E pair normalization and midpoint floor (2026-10-29)

**[PROVED EXACTLY under the retained 16+4 Type-E endpoint hypotheses and independently certified universal 21-line P>1/58]** Using the exact pair identity w_i*w_j=1-a_i-a_j+a_i*a_j, the safe-pair quartic normalization denominator improves from (1-A)^4 to (1-A)^2. The core excess bound additionally retains 1/(1+sqrt(1-A)), reducing its leading linear loss. Combining these improvements with the exact F3 incidence, 184 two-sided safe blocks, isolated center and rank-five frame feedback gives the strict **conditional Type-E midpoint floor A>1/86**, strengthening A>1/98. An exact rational terminal contradiction has margin 9329200545913122660407/324578490573724679952000000 > 0. See [proof](research/tau5_typeE_sharpened_normalization_A_gt_1over86_2026-10-29.md) and [Fraction verifier](research/tau5_typeE_sharpened_normalization_A_gt_1over86_2026-10-29_verify.py).

**[OPEN]** No Type-E elimination; A<=383/504 remains. The 21-line quartic theorem and upstream graph/mass reductions are retained inputs, not independently re-established here. Types C, D, generic e>=27 and non-isolated branches remain open; sparse e=23/e=24 classification still assumes delta(G)>=1. **Global proved range remains 40<=tau_5<=44.**


## D5 isolated-center angular exclusion (2026-10-29)

**[PROVED EXACTLY — standalone algebra; CONDITIONAL TYPE-E APPLICATION]** A new D5 fourth-moment/convex-cap argument proves that, for twenty selected deep-edge projected directions with an isolated center and retained midpoint-energy cap \(A\le383/504\), **every** rotation, relabeling and projective-sign alignment with the 20 D5 root lines has maximum angular error **strictly greater than \(2/25\) radians** (approximately \(4.584^\circ\)). The exact rational terminal contradiction has positive margin approximately \(0.00447213905\). No six-core pairing classification, D5 uniqueness assumption, or new SDP is needed. This is a *D5-neighborhood exclusion*, not a Type-E contradiction; a future D5-rounding argument must supply the incompatible small-angle **upper** bound. The corresponding traceless-projector orbit distance satisfies the exact **Q-template gap** \(\min_{R,\pi}\sum_i\|Q(u_i)-RQ(r_{\pi(i)})R^T\|_F^2>1/80\).

See [proof](research/tau5_typeE_D5_center_angular_exclusion_2026-10-29.md) and [exact SymPy/Fraction verifier](research/tau5_typeE_D5_center_angular_exclusion_2026-10-29_verify.py). **[GLOBAL PROVED RANGE UNCHANGED]** \(40\le\tau_5\le44\). Types C, D, generic \(e\ge27\), and non-isolated branches remain open; sparse \(e=23,24\) classification retains \(\delta(G)\ge1\).


## Shifted fourth-moment D5 angular exclusion (2026-10-29)

**[PROVED EXACTLY — standalone geometry; conditional Type-E application]** A shifted D5 fourth-moment polynomial now couples the isolated-center projection bound to the *total* midpoint-energy budget without charging any quartic penalty to zero-energy safe lines. Under the retained twenty selected Type-E deep edges, isolated center, and \(A\le383/504\), **every** rotation/relabeling/sign matching to the 20 D5 projective lines has maximum angular deviation **strictly greater than \(16/125=0.128\) radians (~7.334°)**, improving the previous \(2/25=0.08\) radians. The D5 traceless-projector orbit squared distance is **>1/32**, improving >1/80. The terminal contradiction uses only exact rational bounds \(8/5-4q_0^2>1273/10000>1265/10000>4(383/504)q_1^2(q_1^2-q_0^2)\).

**[ADDITIONAL CONDITIONAL COROLLARY]** If the separate, previously retained center-harmonic certificate \(A\le0.5669250570031576\) is accepted, the angle exceeds **27/200=0.135 radians** and Q-orbit squared distance exceeds **9/250**. This stronger cap was not independently re-audited in the present note. **[OPEN]** No Type-E elimination or upper bound on D5 distance; Types C,D, generic \(e\ge27\), and non-isolated branches remain unresolved. Global proved range unchanged: **40<=tau_5<=44**.

[Full proof](research/tau5_typeE_D5_shifted_fourth_moment_angle_2026-10-29.md) · [exact verifier](research/tau5_typeE_D5_shifted_fourth_moment_angle_2026-10-29_verify.py).


## Label-free tight-frame separation (2026-10-30)

**[PROVED EXACTLY — standalone]** For the twenty normalized Type-E projected directions \(u_i=z_i/\sqrt{1-a_i}\), isolated center \(v\), center-contact second moment \(s\), and total midpoint energy \(A\), the isolated-center constraints give \(\sum_i(v\cdot u_i)^2\le L=s/2+A/3\). For **every** twenty-vector unit-norm tight frame \(f_i\) in \(\mathbb R^5\), not merely a D5 support-plane model, the maximal rank-one-projector distance satisfies
\[
d=\max_i\|u_iu_i^T-f_if_i^T\|_F
\ge\frac{\sqrt{10-L/2}-\sqrt{2L}}5\quad(L<4).
\]
The normalized Q-frame variance also satisfies \(\|\sum_i(u_iu_i^T-I/5)\|_F^2\ge(5/4)(4-L)^2\).

**[CONDITIONAL Type-E consequences]** With the retained center-harmonic \(q=s-36/5<-983/5000\) and historical \(A\le383/504\), this yields **\(d>1/46\)**. With the stronger retained \(A<567/1000\), **\(d>1/37\)**. With the *additional, not independently recertified* signed-Gram-atlas exclusion \(s\ge209/30\), **\(d>1/34\)** and normalized Q variance **\(>966289/7200000\)**. All three rational thresholds were verified exactly; this supersedes the earlier \(1/150\) D5 support-fibre radius as a separation statement. It is **not** a Type-E elimination, since an incompatible tight-frame proximity upper bound remains missing.

[Full proof](research/tau5_typeE_tight_frame_center_separation_2026-10-30.md) · [Exact rational verifier](research/tau5_typeE_tight_frame_center_separation_2026-10-30_verify.py). **Global proved range remains \(40\le\tau_5\le44\)**.


## Sharp safe Walsh profile and 114-block penalty (2026-10-30)

**[PROVED EXACTLY — universal four-contact algebra]** For a fully safe selected-edge pairing, let d=|z_i.z_j|, T=(m_i.m_j)^2+(z_i.m_j)^2+(m_i.z_j)^2, and s=1/4-(T+d^2). The sharp local profile is T<=1/4-d+3d^2 for d<=1/4 and T<=3(1/2-d)^2 for d>=1/4. It implies dist(d,{0,1/4,1/2})<=2s and, when d>=3/8, T<=(3/4)s. Sharpness is for the abstract four-contact cube, not for global Type-E Gram feasibility.

**[PROVED EXACTLY — conditional on retained Type-E incidence and frame identities]** The 114 safe meeting-support blocks contribute a new nonnegative penalty Phi(d)=d(1-4d) for d<=1/4 and Phi(d)=(2d-1/2)(1-2d) otherwise, giving T70+E_Q/4+M_extra/28 >= A-U+V_edge/2+sum_R114 Phi(d). No D5 geometric alignment or six-exception/six-Q-mode identification is assumed. **[OPEN]** No incompatible upper bound; Type E remains open. See [proof](research/tau5_typeE_sharp_safe_Walsh_profile_2026-10-30.md) and [exact verifier](research/tau5_typeE_sharp_safe_Walsh_profile_2026-10-30_verify.py). Global proved range remains 40<=tau_5<=44.


## Sixteen-isolated Q tomography (2026-10-30)

**[PROVED EXACTLY — finite D5 algebra]** The 16 D5 projective roots remaining after removing four positive star roots have traceless-projector Gram rank 14, nullity 2 and smallest positive eigenvalue `(31-sqrt(481))/40 > 9/40`. The full D5 six-dimensional Q-kernel splits into **four explicit core-reconstruction relations and two isolated K4-cycle relations**.

**[PROVED EXACTLY — universal, conditional on isolated Q-rank 14]** On the full-rank branch, the six exceptional core-core projected squared correlations are exactly determined by safe isolated-isolated and core-isolated correlations via `K_CC=K_CI K_II^+ K_IC`. A 14-root D5 basis has Gram determinant `1/1280`, yielding a finite polynomial Schur-complement formulation. Four safe-only local SOS constraints are exact and D5-sharp. **[CONDITIONAL]** A common D5 labeling with `x<=1/250` and `E2<=1/5` guarantees full isolated rank; neither hypothesis is proved for arbitrary Type E.

See [proof](research/tau5_typeE_D5_16Q_core_tomography_2026-10-30.md) and [exact verifier](research/tau5_typeE_D5_16Q_core_tomography_2026-10-30_verify.py). **[OPEN]** Rank-deficient branch, full Type E, Types C,D, generic e>=27, and non-isolated branches. Sparse e=23/24 classification still assumes delta(G)>=1. **Global proved range unchanged: 40<=tau_5<=44.**


## 21-line raw-defect superadditivity and proof-ledger correction (2026-10-31)

**[PROVED EXACTLY — universal, using the previously proved P>1/58 theorem]** The 2026-10-29 quartic certificate **P>1/58** is stronger than the later 2026-10-31 P>3/196 certificate; the latter must not replace it. For raw coherence defect D, the exact scalar superadditivity inequality **P<=D(1+D)(D+1/2)^2** gives **D>sqrt((1+sqrt(61/29))/8)-1/2=0.05343551507997...>1/19**. This supersedes the much weaker raw D>1/98 bound.

**[CONDITIONAL Type E]** With the retained center/Walsh normalization, **D_C+(18sqrt(3)-53/2)A>(3/4)rho+(3/4)K_safe**, where rho is the new raw-defect constant and (3/4)rho=0.04007663630998... . This is not a Type-E contradiction. [Exact derivation](research/tau5_21line_superadditive_raw_defect_2026-10-31.md) · [verifier](research/tau5_21line_superadditive_raw_defect_2026-10-31_verify.py). **Global proved range unchanged: 40<=tau_5<=44.**


## Type-E coplanar four-core raw-defect gap (2026-10-31)

**[PROVED EXACTLY — conditional only on four coplanar projected core lines]** Put \(\theta=\arccos(2/3)\), \(A_C=\sum_{c\in C}\|m_c\|^2\), and \(D_C=\sum_{c<d\in C}(|z_c\cdot z_d|-1/2)_+\). The four planar core lines with individual midpoint masses \(a_c\le1/4\) satisfy the exact mass-sensitive inequality
\[
D_C\ge 1-\frac{\pi}{4\theta}+\left(\frac{\pi}{3\theta}-1\right)(1-A_C).
\]
In particular, using the retained Type-E cap \(A_C\le383/504\),
\[
\boxed{D_C\ge\frac{383}{504}-\frac{257\pi}{1512\theta}> \frac18.}
\]
Without the total cap, the universal planar four-line bound \(D_C\ge1/9\) is sharp. The strict \(>1/8\) corollary has an exact rational trigonometric certificate, not merely a decimal check.

**[STRATEGIC CONSEQUENCE]** The normalized 21-line raw-defect lower bound \(D_{\rm norm}>0.0534355\) is automatically satisfied by these four coplanar core lines alone, since \(D_{\rm norm}\ge D_C>1/8\). To exclude this branch, pursue a signed-F3/safe-Walsh *upper* bound on \(D_C\), rather than relying solely on modest improvements to the universal 21-line lower bound.

[Complete proof](research/tau5_typeE_coplanar_fourline_defect_gap_2026-10-31.md) · [exact verifier](research/tau5_typeE_coplanar_fourline_defect_gap_2026-10-31_verify.py). **[OPEN]** Type E, Types C and D, generic \(e\ge27\), and non-isolated branches remain open. Sparse \(e=23/24\) classification still requires \(\delta(G)\ge1\). **Global proved range remains \(40\le\tau_5\le44\).**


## Coplanar Type-E four-core Q-minor spectral certificate (2026-11-01)

**[PROVED EXACTLY — conditional on four coplanar projected core lines and retained raw six-core defect cap]** At most one of the six core projective pairs can have angular separation <=5/18 radians. For any three planar core vectors, their 5D traceless-Q Gram satisfies the exact factorization

    det(K_T)=(6/5)*product_{i<j in T}(||z_i||^2||z_j||^2-(z_i.z_j)^2).

At least two of the four Q triple minors exceed the exact rational d0=(6/5)(3/4)^6(9595/34992)^6>9/100000. Thus the four-core Q-Gram has **rank exactly three**, and its smallest positive eigenvalue is **>7/100000**, without any D5 labeling or isolated-Q rank assumption. A complementary cyclic angular argument proves **D_C>=1/2-(8-4sqrt(3))A_C**, so the retained raw defect cap forces **A_C>1/19** in this coplanar branch. The new bound complements, rather than supersedes, the stronger 2026-10-31 large-energy angular certificate.

[Complete proof](research/tau5_typeE_coplanar_Qminor_gap_2026-11-01.md) · [Exact SymPy verifier](research/tau5_typeE_coplanar_Qminor_gap_2026-11-01_verify.py). **[OPEN]** These are necessary conditions only; Type E is not eliminated. Types C,D, generic e>=27, and non-isolated branches remain open; sparse e=23/24 classification retains delta(G)>=1. **Global proved range: 40<=tau_5<=44.**


## Sixteen-line weighted-harmonic 3D/4D leakage (2026-11-01)

**[PROVED EXACTLY — conditional on the retained Type-E 16-isolated-edge safe Walsh constraints and A<=383/504.]** Every three-plane W has isolated projected energy outside W **>7/10**; every four-plane has energy outside W **>1/25**. The proof uses a weighted degree-four positive harmonic polynomial in dimensions three and four, a capped fourth-moment concentration envelope, and exact rational contradiction margins. This improves the previous >3/20 three-plane leakage and extends individual four-plane leakage across the entire retained midpoint cap, without a D5 labeling or rank-13 assumption.

**[PROVED EXACTLY — additionally conditional on rank-13/two-ray/four ambiguous coplanar-core hypotheses.]** The two missing-ray energies satisfy X,Y>1/25, X+Y>7/10 and **XY>33/1250**. Combining the earlier core double-angle wedge theorem with Cauchy-Binet gives a safe 16x4 squared-correlation minor-sum gap **>88209/204800000000** and second nonzero singular value **>297 sqrt(2)/1280000**. This closes the previous *absolute XY-gap* issue only in that conditional branch; it does not eliminate Type E.

See [the exact proof](research/tau5_typeE_16line_weighted_harmonic_leakage_2026-11-01.md) and [rational verifier](research/tau5_typeE_16line_weighted_harmonic_leakage_2026-11-01_verify.py). The stronger October 28 conditional mass/Q bounds are retained and not superseded. **[OPEN]** Need an F3-incidence-sensitive *upper* bound on safe minors or singular values; all other open branches remain open. Global proved range **40<=tau_5<=44**; sparse e=23/24 classification still assumes delta(G)>=1.


## Refined Type-E 16-line harmonic leakage (2026-11-01)

**[PROVED EXACTLY — conditional on retained Type-E safe-Walsh constraints and midpoint cap]** A sharper moment-sum compression in the weighted degree-four harmonic argument gives **leakage >4/5 outside every three-plane** and **>11/250 outside every four-plane** for the 16 isolated projected deep edges. Equivalently, for their 5D frame operator, \(\lambda_4+\lambda_5>4/5\) and \(\lambda_5>11/250\). These supersede the earlier \(>7/10\) and \(>1/25\) estimates, without requiring a D5 labeling, coplanarity, or rank 13.

**[PROVED EXACTLY, CONDITIONALLY]** In the previously specified rank-13/two-ray/four-ambiguous-coplanar-core branch, the missing-ray energies satisfy \(XY>2079/62500\), the safe squared-minor sum is \(>350101521/512000000000000\), and \(\sigma_2(D)>18711\sqrt2/64000000\). These supersede the earlier conditional \(XY>33/1250\), minor, and singular-value estimates. [Proof](research/tau5_typeE_16line_refined_leakage_2026-11-01.md) · [Exact verifier](research/tau5_typeE_16line_refined_leakage_2026-11-01_verify.py).

**[OPEN]** No Type-E exclusion: an F3-incidence-sensitive upper bound on safe minors or \(\sigma_2(D)\) remains necessary. Preserve the stronger broom \(M(F_3)\le89\), matching \(M(P)\ge S/2-28/3\), midpoint \(A\le383/504\), six-core defect bounds, and Musin/Boyvalenkov boundary exclusion. Types C, D, generic \(e\ge27\), and non-isolated branches remain open. Sparse \(e=23/24\) classification remains conditional on \(\delta(G)\ge1\). **Global proved range remains \(40\le\tau_5\le44\).**


## Stronger Type-E isolated sixteen-line spectral gap (2026-11-01)

**[PROVED EXACTLY, CONDITIONAL ON RETAINED ISOLATED-CENTER HARMONIC AND F3 BROOM CERTIFICATES]** The isolated-center harmonic slack >=2595/256 together with M(F3)<=89 forces the **sixteen isolated selected-edge midpoint mass x<11/400**. Reapplying the exact weighted positive-harmonic sixteen-line argument with this small *isolated* mass (rather than the much larger total midpoint cap) gives, for S_I=sum_I z_i z_i^T,

    lambda_4(S_I)+lambda_5(S_I)>531/500=1.062,
    lambda_5(S_I)>73/200=0.365.

These supersede the previous cap-only >4/5 and >11/250. The exact contradiction margins are 1042276961532727/491520000000000000 (three-plane) and 843766658257/209715200000000 (four-plane).

**[ADDITIONALLY CONDITIONAL on the retained rank-13/two-ray/ambiguous coplanar-core hypotheses]** Missing-ray energies obey XY>50881/200000; the safe squared-minor sum is >209698969041/5242880000000000 and sigma_2(D)>457929sqrt(2)/204800000 (~0.00316216). These strengthen the previous conditional minor and singular-value floors by ~58.5x and ~7.65x. Neither the rank/two-ray hypotheses nor a Type-E contradiction is proved by this step.

[Full proof](research/tau5_typeE_small_isolated_mass_harmonic_spectral_gap_2026-11-01.md) · [Exact verifier](research/tau5_typeE_small_isolated_mass_harmonic_spectral_gap_2026-11-01_verify.py). **[OPEN]** An F3-incidence-sensitive *upper* bound on safe minors or sigma_2(D) is still missing; Types C/D, generic e>=27 and non-isolated branches remain open. Sparse e=23/24 classification still requires delta(G)>=1. Global proved range **40<=tau_5<=44**.


## Label-free coplanar-core Type-E tomography (2026-11-01)

**[PROVED EXACTLY — standalone quadratic-lift lemma; CONDITIONAL Type-E application]** For any n vectors w_i in R^2 with sum w_i w_i^T >= c I_2, the n-by-3 quadratic-lift matrix B of w_i w_i^T satisfies **sigma_2(B)^2 >= c^2/(4n)**. The proof uses a positive-semidefinite top eigenmatrix and a two-dimensional double-angle variance inequality.

In the **coplanar four-core** Type-E branch, combine the retained isolated sixteen-line frame bound lambda_min(S_I)>73/200 and the coplanar four-core Q-Gram bound lambda_3(K_C)>7/100000. The safe 16-by-4 squared-correlation matrix D_ic=(z_i.z_c)^2 then has **rank at least two**, **sigma_2(D)>(73/1600)sqrt(7/100000)>3/8000**, and total squared 2-by-2 minors **>1789089183/655360000000000000 (~2.73e-9)**. Crucially, this needs **no isolated-Q rank-13 hypothesis, no two-ray factorization, no D5 labeling, and no four-ambiguous-completion hypothesis**. It does still assume core coplanarity and the two upstream spectral certificates. The earlier, numerically stronger tomography bounds retain their additional hypotheses and are not superseded.

[Exact proof](research/tau5_typeE_coplanar_label_free_tomography_2026-11-01.md) · [Fraction/SymPy verifier](research/tau5_typeE_coplanar_label_free_tomography_2026-11-01_verify.py). **[OPEN]** No incompatible upper certificate and no Type-E exclusion; Types C,D, generic e>=27 and non-isolated branches remain open. Sparse e=23/24 classification still requires delta(G)>=1. **Global proved range unchanged: 40<=tau_5<=44.**


## Midpoint majorization and Q-frame stability (2026-11-01)

**[PROVED EXACTLY — conditional on retained October 28 Type-E harmonic/scalar certificates]** The stronger midpoint cap \(A_*\approx0.5669250570\) admits a second-order concentration refinement \(A+(5/14)\delta_I+(5/7)\delta_C+\Xi/392\le A_*\) in the high-core-mass branch. The projected frame obeys \(\sum_{i<j}(z_i\cdot z_j)^2\ge28.2677055569\ldots+(\delta_I+\delta_C+V_z)/2\). Transferring through the six-exception defect ceiling forces at least 41 of 184 safe pairings and at least 31 of 120 isolated-isolated pairings to have absolute projected correlation \(>1/3\). These are necessary conditions, **not a Type-E exclusion**. [Proof](research/tau5_typeE_midpoint_majorization_Qstability_2026-11-01.md) · [verifier](research/tau5_typeE_midpoint_majorization_Qstability_2026-11-01_verify.py).

## Sharp quadratic-lift and stronger coplanar Type-E tomography (2026-11-01)

**[PROVED EXACTLY — standalone]** For \(n\) planar vectors with \(\sum_iw_iw_i^T\succeq cI_2\), the symmetric quadratic-lift matrix satisfies the **sharp** inequality \(\sigma_2(B)^2\ge c^2/n\), improving the former \(c^2/(4n)\) lemma fourfold. Equality holds for equally spaced projective directions.

**[PROVED EXACTLY — conditional on coplanar F3 core and retained isolated-frame/core-Q certificates]** The fully safe \(16\times4\) squared-correlation matrix satisfies \(\sigma_2(D)^2>37303/64000000000\), so \(\sigma_2(D)>0.0007634522\), and the sum of squared \(2\times2\) minors is \(>23387172587863/1638400000000000000000\approx1.42744\times10^{-8}\). The minor floor is 5.23 times the previous label-free result. No D5 labeling, rank-13 assumption or two-ray factorization is used, but **core coplanarity remains an explicit hypothesis**. [Exact proof](research/tau5_quadratic_lift_sharp_tomography_2026-11-01.md) · [verifier](research/tau5_quadratic_lift_sharp_tomography_2026-11-01_verify.py). **[OPEN]** No incompatible F3-incidence-sensitive upper bound yet; Type E, C, D, generic \(e\ge27\) and non-isolated branches remain open. Sparse \(e=23/24\) classification requires \(\delta(G)\ge1\). Global proved range **\(40\le\tau_5\le44\)**.


## Noncoplanar Type-E core-Q spectral gap and coplanar tomography upgrade (2026-11-01)

**[PROVED EXACTLY — standalone dual-tensor lemma; Type-E consequence conditional on retained six-core raw-defect ceiling]** The four F3 core projected vectors have traceless-projector Gram with **lambda_3(K_C)>1/2500 and rank at least three, without assuming core coplanarity**. The exact proof uses the raw-defect cap to show at most one core pair has projective angle <=5/18, and constructs bounded dual symmetric tensors for a separated triple. This supersedes the earlier coplanar-only lambda_3>7/100000 certificate as a lower bound, but does not establish coplanarity or rank exactly three.

**[PROVED EXACTLY — additionally conditional on coplanarity, isolated-frame lambda_min(S_I)>73/200, and retained harmonic mass cap]** The fully safe 16-by-4 squared-correlation matrix satisfies **sigma_2(D)>73/40000=0.001825** and squared 2-by-2 minor sum **>3341024655409/40960000000000000000 (~8.1568e-8)**, improving the previous label-free minor floor by **40/7**. A separate standalone theorem extends the sharp quadratic-lift inequality sigma_2(B)^2>=c^2/n from two dimensions to every ambient dimension d>=2; it does **not** by itself remove coplanarity from the tomography transfer.

[Exact proof](research/tau5_typeE_nonplanar_core_Q_gap_2026-11-01.md) · [rational verifier](research/tau5_typeE_nonplanar_core_Q_gap_2026-11-01_verify.py). **[OPEN]** No Type-E exclusion or incompatible upper certificate; Types C, D, generic e>=27, and non-isolated branches remain open. Sparse e=23/24 classification still assumes delta(G)>=1. Global proved range **40<=tau_5<=44**.


## Sharp F3 canonical-matching spectral midpoint floor (2026-11-01)

**[PROVED EXACTLY — standalone eight-unit-vector theorem; Type-E application conditional on the F3 graph]** The four degree-three F3 vertices form a C4 and the four degree-two vertices form two opposite K2 edges after deleting the unique all-singleton matching 04|23|17|56. A D4-averaged 8-by-8 Gram, three Fourier PSD blocks, and an exact weighted AM-GM supporting hyperplane prove that the canonical matching midpoint energy satisfies

    C_can > 2-(sqrt(6)+sqrt(2))/2 = 0.06814834742186... > 681/10000.

The constant is the **sharp infimum** even with all ten F3 edges strictly deep and the other 18 endpoint contacts safe, witnessed by a rank-three Fourier Gram family. The theorem requires only the six nonmatching deep contacts; no numerical SDP or D5 labeling. It improves the earlier unconditional all-singleton C>1/96 and the separately conditional C>33/500 for **this canonical matching**. Crucially, the F3 mass theorem may select one of the other two perfect matchings: **no matching-transfer theorem has been proved**, and Type E remains open.

[Proof and sharp witness](research/tau5_F3_canonical_matching_spectral_floor_2026-11-01.md) · [Exact verifier](research/tau5_F3_canonical_matching_spectral_floor_2026-11-01_verify.py). Types C,D, generic e>=27 and non-isolated branches remain open; sparse e=23/e=24 classification still requires delta(G)>=1. **Global proved range unchanged: 40<=tau_5<=44.**

## F3 matching-transfer via exact Fourier SOS (2026-11-01)

**[PROVED EXACTLY — standalone F3 incidence lemma]** For each of the two alternative perfect matchings of the ten-edge F3, an explicit Klein-four Fourier-block PSD certificate gives `C(P)=sum ||(u_i+u_j)/2||^2 > 505/63488>1/128`. The prior sharp canonical-matching theorem gives `C(P0)>2-(sqrt(6)+sqrt(2))/2`; hence **every** F3 perfect matching, including the one selected by the retained mass theorem, satisfies `C(P)>505/63488>1/128`. This closes the elementary all-matchings positive-energy transfer gap, **not Type E itself**. The bound is not asserted sharp, and no rank-five realization or global exclusion follows.

See [exact proof](research/tau5_F3_alternative_matching_fourier_SOS_2026-11-01.md) and [SymPy verifier](research/tau5_F3_alternative_matching_fourier_SOS_2026-11-01_verify.py). Preserve the stronger broom bound `M(F3)<=89`, matching bound `M(P)>=S/2-28/3`, midpoint cap `A<=383/504` (plus separately conditional harmonic refinements), and Musin/Boyvalenkov boundary exclusion. **Global proved range unchanged: 40<=tau_5<=44.**


## Near-sharp exact F3 alternative-matching floor (2026-11-01)

**[PROVED EXACTLY — standalone eight-vector theorem; conditional Type-E transfer]** A new positive Klein-four Fourier-SOS certificate improves both alternative F3 matching midpoint floors to **C(P)>2035298537/219942800000 = 0.009253762964734468...**, a **16.34% improvement** over 505/63488. Together with the stronger canonical-matching theorem, this holds for **every F3 perfect matching**, including the mass-selected one. A separate exact **rank-four** rational Gram witness realizes **C(P1)=57836333103311793/6250000000000000000 = 0.009253813296529887...** with all ten deep contacts strict and all eighteen other pairs safe. Thus the alternative-matching infimum is bracketed to an absolute width **<5.04e-8**, without claiming sharpness or using numerical SDP as proof.

[Proof and rational rank-four witness](research/tau5_F3_alternative_nearsharp_2026-11-01.md) · [Exact SymPy verifier](research/tau5_F3_alternative_nearsharp_2026-11-01_verify.py).

**[OPEN]** This does **not** eliminate Type E or force A>383/504. Preserve broom M(F3)<=89, matching M(P)>=S/2-28/3, all midpoint/harmonic/Q-frame results with their original conditions, and Musin/Boyvalenkov boundary exclusion. Types C,D, generic e>=27, and non-isolated branches remain open. Sparse e=23/e=24 classification requires delta(G)>=1. **Global proved range remains 40<=tau_5<=44.**


## Quantitative 21-line parity obstruction (2026-11-01)

**[PROVED EXACTLY — standalone]** For any 21 unit vectors in R^5, the positive quartic defect E = sum_{i<j} ( (u_i.u_j)^4 - (u_i.u_j)^2/4 )_+ satisfies **E>1/341**. The proof combines the degree-4 positive Gegenbauer polynomial, rounded contact degrees, handshake parity, and a trace-free nuclear-norm inequality. This independently quantifies the classical antipodal 21-line integrality obstruction; it does **not** prove tau_5=40. **[CONDITIONAL TYPE E]** The normalized 20 projected directions plus isolated center satisfy 1/341 < E <= (320/81)A+(49/54)A_C+2D_raw, which is not yet contradictory. See [proof](research/tau5_21line_parity_quartic_2026-11-01.md) and [exact verifier](research/tau5_21line_parity_quartic_2026-11-01_verify.py). Global proved range remains 40<=tau_5<=44.

## 2026-11-01 — stronger quantitative 21-line integrality stability

**[PROVED EXACTLY — standalone]** A refined rounded-contact edge-count and frame-variance argument improves the quartic defect floor for any 21 unit vectors in R^5 from E>1/341 to **E>27/2000**, and the linear coherence excess from >2/1023 to **>9/1000**. Proof and exact rational verifier: [research note](research/tau5_21line_edgecount_stability_2026-11-01.md), [verifier](research/tau5_21line_edgecount_stability_2026-11-01_verify.py). **[CONDITIONAL TYPE E]** The six-exception transfer strengthens but does not eliminate Type E. Global proved range remains 40≤τ₅≤44.


## Exact F3 alternative matching optimum and October 28 audit correction (2026-11-01)

**[PROVED EXACTLY — standalone F3]** The two alternative perfect matchings of the ten-edge F3 graph, with **both sides** of every nonedge constraint enforced, have the exact algebraic sharp midpoint-energy infimum **C*=0.0092538130462245022...**, strictly above the previous near-sharp rational lower 0.0092537629647. A degree-six isolating polynomial, rank-three boundary primal, positive-semidefinite Fourier dual, and strict rank-four approaching family prove optimality without numerical SDP. With the stronger canonical-matching theorem, this is the sharp **all-matchings** F3 energy floor.

**[IMPORTANT AUDIT CORRECTION]** The older October 28 claim that 0.009015233432... was sharp is **false for the full F3 graph**: its purported witness has **nonedge** correlations G_16=G_34=-1/2-2v<-1/2, violating two-sided safety. The old stress inequality remains a valid weaker lower bound, but its sharpness/strict-feasibility claims are withdrawn; the original note now carries an erratum. [Corrected proof](research/tau5_F3_alternative_exact_sharp_audit_2026-11-01.md) · [exact verifier](research/tau5_F3_alternative_exact_sharp_audit_2026-11-01_verify.py).

**[CONDITIONAL TYPE E]** Under the separately retained at-most-three-active core estimate d_core<=sqrt(3)*A_C/2, the local slack improves to A_C-d_core>(1-sqrt(3)/2)*C*=0.0012397758663...>12397/10000000 (historical value 0.001207812... superseded). The mass-selected F3 matching has A_C>C*, but this is compatible with the retained energy cap and **does not eliminate Type E**. Types C, D, generic e>=27 and non-isolated branches remain open; sparse e=23/24 classification still assumes delta(G)>=1. Retain M(F3)<=89, M(P)>=S/2-28/3 and Musin/Boyvalenkov. **Global proved range remains 40<=tau_5<=44.**


## Type E: mixed-Walsh budget and F3 matching incidence (2026-11-01)

**[PROVED EXACTLY — conditional on retained Type-E harmonic/scalar certificates]** The total nonprojective Walsh energy across all 190 distinguished-edge pairings satisfies

`R=sum_{i<j}[(m_i.m_j)^2+(m_i.z_j)^2+(z_i.m_j)^2]<111/40=2.775.`

The exact identity is `R=1/10+4A-A^2/10-U/2-q/4+||T||_F^2/8-V_z/2`; the upper bound uses the retained harmonic slack envelope, center-to-Q anisotropy, and core-mass Cauchy inequality. This is not a Type-E exclusion.

**[PROVED EXACTLY — graph/Walsh algebra]** F3 has three perfect matchings. For the canonical matching the six inter-edge deep-contact multiplicities are `1,1,1,1,1,1`; for either alternative they are `0,1,1,1,1,2`. Thus an **alternative mass-selected matching** has 185 safe pairings and at most five exceptional core pairings. The unique double-deep block forces the two matching midpoints to have negative inner product. Safe Walsh blocks satisfy `max(|m_i.m_j|,|z_i.z_j|)+max(|m_i.z_j|,|z_i.m_j|)<=1/2`.

**[PROVED EXACTLY — conditional on alternative matching and retained Q/defect ceilings]** At least **43 of 185** safe pairings have `|z_i.z_j|>1/3`, and on each of them both cross-midpoint coefficients have magnitude below `1/6`. In the canonical case retain the previously proved **42 of 184** bound; do not silently upgrade the unconditional result. [Proof](research/tau5_typeE_mixed_Walsh_incidence_2026-11-01.md) · [exact verifier](research/tau5_typeE_mixed_Walsh_incidence_2026-11-01_verify.py).

**[OPEN]** Type E, Type C global/boundary, Type D, generic e>=27, and non-isolated branches. Sparse e=23/24 classification still assumes delta(G)>=1. Retain M(F3)<=89, M(P)>=S/2-28/3, and Musin/Boyvalenkov. Global proved range **40<=tau_5<=44**.


## D5 Q-Gram spectral gap and six-mode kernel audit (2026-11-01)

**[PROVED EXACTLY — standalone]** The 20-by-20 Q-Gram of the exact D5 20-line template has spectrum 0 (multiplicity 6), 1 (multiplicity 10), and 3/2 (multiplicity 4). The smallest positive eigenvalue is exactly 1. An explicit rational projector onto its kernel yields sharp coercivity dist(c,ker K0)^2 <= c^T K0 c <= (3/2)dist(c,ker K0)^2. **Conceptual correction:** Every Q-Gram of 20 vectors in R5 has nullity at least six, because traceless symmetric 5-by-5 matrices form a 14-dimensional space. The count six alone is not D5-specific and does not identify the six Type-E exceptional pairings.

**[PROVED EXACTLY — conditional on retained Type-E Q-anisotropy]** For any rotated, signed and relabeled D5 template v_i and Type-E projected vectors z_i, the squared Euclidean template distance D=sum_i ||z_i-v_i||^2 satisfies D>9/800. The general exact stability inequality is V_z+A^2/5 <= (4 sqrt(D)+D)^2. The six-mode D5 residual is >949/100000. These are quantitative non-D5 separation results, **not** a Type-E exclusion. Kernel transport is conditional on independently establishing a D5 support labeling and Q-Gram operator-norm closeness, neither of which is currently proved. [Proof](research/tau5_d5_Q_spectral_gap_2026-11-01.md) · [exact verifier](research/tau5_d5_Q_spectral_gap_2026-11-01_verify.py).

**[OPEN]** Type E, C global/boundary, D, generic e>=27 and non-isolated branches. Sparse e=23/24 classification assumes delta(G)>=1. Preserve M(F3)<=89, M(P)>=S/2-28/3 and Musin/Boyvalenkov. Global proved range **40<=tau_5<=44**.


## Improved 21-line quartic defect via exact rounded-degree rigidity (2026-11-01)

**[PROVED EXACTLY — standalone]** For every 21 unit vectors in R^5, the positive quartic defect
`E=sum_{i<j}[ (u_i.u_j)^2((u_i.u_j)^2-1/4) ]_+`
satisfies **E>1/64**, and the linear coherence excess
`sum_{i<j}(|u_i.u_j|-1/2)_+>1/96`. This supersedes the earlier 27/2000 and 9/1000 bounds. The proof combines the positive degree-2/4 harmonic identity, quartic rounding, an exact e=134 rounded-edge count, the resulting frame-variance bound t<27/1000, and an integer degree-discrepancy contradiction. All strict comparisons are rationally verified.

[Proof](research/tau5_21line_quartic_one64_2026-11-01.md) · [exact verifier](research/tau5_21line_quartic_one64_2026-11-01_verify.py).

**[CONDITIONAL TYPE E]** The retained normalized-21-line transfer now requires `1/64<(320/81)A+(49/54)A_C+2D_raw`, which is not yet contradictory. This is **not** a Type-E elimination. Types C/D, generic e>=27 and non-isolated branches remain open; sparse e=23/e=24 classification still requires delta(G)>=1. Preserve M(F3)<=89, M(P)>=S/2-28/3, A<=383/504 and Musin/Boyvalenkov. **Global proved range unchanged: 40<=tau_5<=44.**


## Type E 16-line mass-sensitive spectral leakage (2026-11-01)

**[PROVED EXACTLY — under explicit geometric assumptions; conditional Type-E application]** Using the stronger isolated midpoint mass x<11/400 from the retained isolated-center harmonic/F3 broom certificates, a new weighted-harmonic upper envelope exploits total mass rather than a loose pairwise midpoint cap. For the 16 isolated projected vectors, every 3-plane W has perpendicular squared-energy **>59/50**, and every 4-plane W has perpendicular squared-energy **>429/1000**. Thus the isolated frame operator obeys lambda_4+lambda_5>1.18 and lambda_5>0.429. This improves the preceding 531/500 and 73/200 bounds without D5 labeling or core coplanarity. See [exact derivation](research/tau5_typeE_16line_mass_sensitive_leakage_2026-11-01.md) and [rational checker](research/tau5_typeE_16line_mass_sensitive_leakage_2026-11-01_verify.py).

**[AUDIT CORRECTION]** The existing universal 21-line quartic bound P>1/58 (2026-10-29) is stronger than the subsequently reported P>1/64; do not regress to 1/64 as the best known internal certificate.

**[OPEN]** No Type-E exclusion. C, D, generic e>=27 and non-isolated branches remain open; sparse e=23/24 classifications still assume delta(G)>=1. Global proved range **40<=tau_5<=44**.


## Type E alternative matching — signed four-cross SOS (2026-11-21)

**[PROVED EXACTLY — algebraic branch lemma, conditional Type-E application]** For either alternative F3 perfect matching, the unique zero-deep and double-deep core pairings are disjoint. The double-deep pairing forces its two core midpoints to have **negative** inner product. In the branch where the four remaining singleton core pairings all have positive projective defect, an explicit exact SOS identity gives

`T < A_C/sqrt(2)`,

where `T` is the sum of positive projected-correlation defects plus sign-sensitive midpoint leakage on those four pairings (and the double pairing if active) and `A_C` is their four-midpoint energy. The exact residual includes a strictly positive multiple of the double-deep midpoint anti-correlation. This improves the unconstrained five-edge spectral coefficient `(sqrt(17)-1)/4` to `1/sqrt(2)` in **this branch**. Under the separately retained conditional harmonic cap `A<0.567`, it implies `T<0.405`. Other possible positive-defect support subsets are not covered, and **Type E is not excluded**. Global conservative bound remains `40<=tau_5<=44`.

[Proof and strict SOS formula](research/tau5_typeE_alt_matching_double_sign_SOS_2026-11-21.md) · [Exact symbolic/incidence verifier](research/tau5_typeE_alt_matching_double_sign_SOS_2026-11-21_verify.py).


## D5 support-energy anisotropy identity (2026-12-08)

**[PROVED EXACTLY — weighted D5 algebra; CONDITIONAL Type-E use.]** For the full twenty-line D5 alignment with midpoint energies a_{ij}^{+/-}, put p_{ij}=a_{ij}^+ + a_{ij}^-, A=sum p_{ij}, and d_i=sum_{j != i} p_{ij}. The trace-free five-dimensional projected-frame variance has the exact sum-of-squares form

\[
V=\frac14\sum_i(d_i-2A/5)^2
 +\frac12\sum_{i<j}(a_{ij}^+-a_{ij}^-)^2.
\]

This makes coordinate-support degree imbalance and +/- sign-pair energy imbalance separately visible. It is **equivalent to**, not stronger than, the established weighted-D5 Q-frame formula; the full D5 labeling needed to apply it to general Type E **has not been proved**. The identity does not identify Q-kernel nullity with Type-E exceptional pairings, force a positive universal variance floor, or exclude Type E. Audit-ready [derivation](research/tau5_D5_support_energy_variance_2026-12-08.md) and [dependency-free 20-variable rational verifier](research/verify_tau5_D5_support_energy_variance_2026_12_08.py). **Global proved range unchanged: 40 <= tau_5 <= 44.**
