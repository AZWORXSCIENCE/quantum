# Derivations: Entanglement

- **Concept ID:** `quantum.fundamentals.entanglement` | **Version:** `0.1.0`
- **Conventions:** $\mathcal{H}_{AB} = \mathbb{C}^2 \otimes \mathbb{C}^2 \cong \mathbb{C}^4$ with big-endian basis $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$.

## Derivation 1: Algebraic Determinant Criterion for Pure Two-Qubit Separability

### Starting Assumptions
Let $|\Psi_{AB}\rangle = c_{00}|00\rangle + c_{01}|01\rangle + c_{10}|10\rangle + c_{11}|11\rangle \in \mathbb{C}^4$ be a normalized pure state ($\sum_{x,y}|c_{xy}|^2 = 1$) [nielsen_chuang_2010, preskill_ph219].

### Step-by-Step Derivation
1. **Necessity ($\text{separable} \implies c_{00}c_{11} - c_{01}c_{10} = 0$):** Suppose $|\Psi_{AB}\rangle = (a_0|0\rangle + a_1|1\rangle)\otimes(b_0|0\rangle + b_1|1\rangle)$. Matching basis amplitudes gives $c_{00} = a_0 b_0$, $c_{01} = a_0 b_1$, $c_{10} = a_1 b_0$, $c_{11} = a_1 b_1$. Therefore:
$$c_{00}c_{11} - c_{01}c_{10} = (a_0 b_0)(a_1 b_1) - (a_0 b_1)(a_1 b_0) = 0.$$
2. **Sufficiency ($c_{00}c_{11} - c_{01}c_{10} = 0 \implies \text{separable}$):** Arrange amplitudes in $M = \begin{pmatrix}c_{00} & c_{01}\\ c_{10} & c_{11}\end{pmatrix}$. Since $|\Psi_{AB}\rangle$ is normalized, $M \neq \mathbf{0}$. If $\det(M) = c_{00}c_{11} - c_{01}c_{10} = 0$, the two rows of $M$ are linearly dependent, so there exist $(a_0, a_1)$ and $(b_0, b_1)$ (normalized) such that $M_{xy} = a_x b_y$, yielding $|\Psi_{AB}\rangle = |\psi_A\rangle\otimes|\psi_B\rangle$.

### Physical Interpretation and Limitations
For $|\Phi^+\rangle$, $D = \frac{1}{\sqrt{2}}\cdot\frac{1}{\sqrt{2}} - 0 = \frac{1}{2} \neq 0$, proving $|\Phi^+\rangle$ is entangled. This determinant criterion holds **only for pure two-qubit states**; mixed states require density-matrix separability tests.

## Derivation 2: Partial Trace and Marginal Distributions for Bell States

### Starting Assumptions
For $\rho_{AB} = |\Psi_{AB}\rangle\langle\Psi_{AB}|$, the reduced density operator on $A$ is defined by $\rho_A = \mathrm{Tr}_B(\rho_{AB}) = \sum_{y\in\{0,1\}} (I_A \otimes \langle y|_B)\rho_{AB}(I_A \otimes |y\rangle_B)$ [nielsen_chuang_2010, preskill_ph219].

### Step-by-Step Derivation
For $|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)$:
$$\rho_{AB} = \frac{1}{2}\left(|00\rangle\langle 00| + |00\rangle\langle 11| + |11\rangle\langle 00| + |11\rangle\langle 11|\right).$$
Evaluate the partial trace over subsystem $B$ using $\mathrm{Tr}_B(|j\rangle\langle k|_B) = \langle k|j\rangle = \delta_{jk}$:
$$\rho_A = \frac{1}{2}\left(|0\rangle\langle 0|\langle 0|0\rangle + |0\rangle\langle 1|\langle 1|0\rangle + |1\rangle\langle 0|\langle 0|1\rangle + |1\rangle\langle 1|\langle 1|1\rangle\right) = \frac{1}{2}\left(|0\rangle\langle 0| + |1\rangle\langle 1|\right) = \frac{1}{2}I.$$
Its diagonal entries give Alice's computational-basis marginals $P_A(0) = \langle 0|\rho_A|0\rangle = 1/2$ and $P_A(1) = 1/2$, while $\mathrm{Tr}(\rho_A^2) = \mathrm{Tr}(\frac{1}{4}I) = 1/2$. Identical calculation yields $\rho_B = \frac{1}{2}I$ for all four Bell states $|\Phi^\pm\rangle, |\Psi^\pm\rangle$.

### Physical Interpretation and Limitations
Maximum global entanglement correlates with maximum local mixedness ($\mathrm{Tr}(\rho_A^2) = 1/2$). In general, $\mathrm{Tr}(\rho_A^2) = 1 - 2|c_{00}c_{11} - c_{01}c_{10}|^2 = 1 - \frac{1}{2}C(\psi)^2$.

## Derivation 3: Proof of the No-Signalling Theorem for Local Unitaries and Measurements

### Starting Assumptions
Let $\rho_{AB}$ be any bipartite density operator (pure or mixed) shared by Alice ($A$) and Bob ($B$), $U_A$ any unitary operator on $\mathcal{H}_A$, and $\{P_m^A\}$ any complete set of orthogonal projective measurements on $\mathcal{H}_A$ ($\sum_m P_m^A = I_A$, $(P_m^A)^\dagger P_m^A = P_m^A$) [ghirardi_rimini_weber_1980, preskill_ph219].

### Step-by-Step Derivation
1. **Invariance under local unitary $U_A \otimes I_B$:** By cyclicity of the partial trace on subsystem $A$:
$$\rho'_B = \mathrm{Tr}_A\!\left[(U_A \otimes I_B)\rho_{AB}(U_A^\dagger \otimes I_B)\right] = \mathrm{Tr}_A\!\left[(U_A^\dagger U_A \otimes I_B)\rho_{AB}\right] = \mathrm{Tr}_A\!\left[(I_A \otimes I_B)\rho_{AB}\right] = \rho_B.$$
2. **Invariance under non-selective local projective measurement $\{P_m^A\}$:** When Alice measures without sending her outcome $m$ to Bob, Bob's ensemble-averaged density operator is:
$$\rho^{\text{meas}}_B = \sum_m \mathrm{Tr}_A\!\left[(P_m^A \otimes I_B)\rho_{AB}(P_m^A \otimes I_B)\right] = \mathrm{Tr}_A\!\left[\left(\sum_m (P_m^A)^2 \otimes I_B\right)\rho_{AB}\right] = \mathrm{Tr}_A\!\left[(I_A \otimes I_B)\rho_{AB}\right] = \rho_B.$$

### Physical Interpretation and Limitations
Since every observable probability on Bob's side is computed solely from $\mathrm{Tr}(M_B \rho_B)$, no local action or measurement basis choice by Alice can change any statistical distribution accessible to Bob—ruling out faster-than-light communication via entanglement.

## Derivation 4: Theoretical CHSH Quantum Prediction for $|\Phi^+\rangle$

### Starting Assumptions
Consider ideal state $|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)$ and $X$–$Z$ plane Hermitian observables $O(\theta) = \cos\theta\,Z + \sin\theta\,X$ with eigenvalues ±1 [chsh_1969, cirelson_1980].

### Step-by-Step Derivation
Using $\langle\Phi^+|Z\otimes Z|\Phi^+\rangle = +1$, $\langle\Phi^+|X\otimes X|\Phi^+\rangle = +1$, and $\langle\Phi^+|Z\otimes X|\Phi^+\rangle = \langle\Phi^+|X\otimes Z|\Phi^+\rangle = 0$:
$$E(\theta_A, \theta_B) = \langle\Phi^+|O(\theta_A)\otimes O(\theta_B)|\Phi^+\rangle = \cos\theta_A\cos\theta_B + \sin\theta_A\sin\theta_B = \cos(\theta_A - \theta_B).$$
Choosing $(a_0, a_1, b_0, b_1) = (0, \pi/2, \pi/4, -\pi/4)$ gives:
$$S = \cos(-\pi/4) + \cos(\pi/4) + \cos(\pi/4) - \cos(3\pi/4) = \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - \left(-\frac{1}{\sqrt{2}}\right) = 2\sqrt{2} > 2.$$

### Physical Interpretation and Limitations
Any local hidden-variable assignment $A_0, A_1, B_0, B_1 \in \{-1, +1\}$ satisfies $A_0(B_0+B_1) + A_1(B_0-B_1) = \pm 2$, forcing $|S|_{\text{LHV}} \le 2$ [nobel_committee_2022]. Quantum mechanics reaches Tsirelson's exact upper bound $2\sqrt{2}$ [cirelson_1980]; experimental verification requires physical Bell tests [hensen_et_al_2015, giustina_et_al_2015].

## Supporting References

[nielsen_chuang_2010], [preskill_ph219], [schrodinger_1935], [bell_1964], [chsh_1969], [cirelson_1980], [ghirardi_rimini_weber_1980], [hensen_et_al_2015], [giustina_et_al_2015], [nobel_committee_2022].
