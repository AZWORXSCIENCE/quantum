# Quantum States

## 1. Concept Identity and Version

- **Concept ID:** `quantum.fundamentals.quantum-states`
- **Title:** Quantum States
- **Domain:** `quantum`
- **Level:** `beginner`
- **Version:** `0.1.0`
- **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (draft-active; pending independent human scientific review)
- **Prerequisites:** `chemistry.fundamentals.atomic-structure`, `math.probability.discrete-intro`

## 2. Introduction

In physics, a **state** is the mathematical specification that summarizes everything needed to predict the future behavior and measurement statistics of a physical system. In classical mechanics, the state of a point particle is a list of definite real numbers—its position and momentum—and even classical statistical ignorance is encoded by a vector of non-negative real probabilities summing to unity. Quantum mechanics replaces this framework with a fundamentally different mathematical object: a unit vector (more precisely, a normalized ray) in a complex inner-product vector space called a **Hilbert space** [shankar_1994, nielsen_chuang_2010].

This concept develops the finite-dimensional mathematical structure of quantum states for idealized two-level ($d = 2$) and four-level ($d = 4$) systems. Complex arithmetic, column vectors, complex conjugation, inner products, orthogonality, normalization, and phase conventions are introduced locally so the formalism is self-contained for learners arriving from introductory atomic chemistry and discrete probability.

## 3. Physical Motivation

At the turn of the twentieth century, classical mechanics and classical electromagnetism failed to account for discrete atomic spectra, blackbody radiation, the photoelectric effect, and atomic stability [shankar_1994, mit_ocw_804_2016]. A decisive empirical demonstration of discrete state spaces came from the 1922 Stern–Gerlach experiment [gerlach_stern_1922]. When a collimated beam of electrically neutral silver atoms passed through a strongly inhomogeneous magnetic field, classical physics predicted a continuous vertical band on the collector plate because an atomic magnetic dipole could orient at any angle $\theta \in [0,\pi]$. Instead, Gerlach and Stern observed two sharply separated deposits, demonstrating that the projected magnetic moment (later identified with the spin-1/2 degree of freedom of the unpaired $5s$ valence electron) takes only two discrete values along the field axis [gerlach_stern_1922, griffiths_schroeter_2018].

Equally pivotal was Max Born's 1926 statistical interpretation of quantum amplitudes [born_1926]: the complex-valued quantities appearing in quantum mechanics are not direct matter densities or classical probabilities, but **probability amplitudes** whose squared moduli determine measurement probabilities. Because amplitudes are complex numbers that can cancel or reinforce when combined, a quantum state encodes phase relationships that no classical probability distribution can capture [mit_ocw_804_2016, watrous_ibm_bqi_2025].

## 4. Scientific Definitions

- **Hilbert Space ($\mathcal{H}$):** A complete vector space over the complex numbers $\mathbb{C}$ equipped with an inner product [griffiths_schroeter_2018, shankar_1994]. Every finite-dimensional complex inner-product space $\mathbb{C}^d$ is automatically complete and therefore a Hilbert space.
- **Pure Quantum State (Ket $|\psi\rangle$):** A unit-norm column vector $|\psi\rangle \in \mathbb{C}^d$ satisfying $\langle\psi|\psi\rangle = 1$, where vectors differing by a unit-modulus scalar $e^{i\gamma}$ ($\gamma \in \mathbb{R}$) represent the same physical state (a **ray** in Hilbert space) [nielsen_chuang_2010, preskill_ph219].
- **Bra ($\langle\phi|$):** The dual row vector obtained by taking the Hermitian conjugate (transpose and elementwise complex conjugate) of the ket $|\phi\rangle$: $\langle\phi| = (|\phi\rangle)^\dagger$ [dirac_1939, shankar_1994].
- **Probability Amplitude ($c_k$):** A dimensionless complex coefficient $c_k = \langle k|\psi\rangle \in \mathbb{C}$ associated with an orthonormal basis state $|k\rangle$.
- **Computational Basis:** The canonical orthonormal basis of $\mathbb{C}^2$, namely $|0\rangle = (1, 0)^T$ and $|1\rangle = (0, 1)^T$, and of $\mathbb{C}^4$, namely $|00\rangle, |01\rangle, |10\rangle, |11\rangle$ [nielsen_chuang_2010, watrous_ibm_bqi_2025].
- **Orthogonality and Orthonormality:** Two nonzero vectors $|\phi\rangle$ and $|\psi\rangle$ are **orthogonal** if $\langle\phi|\psi\rangle = 0$. A basis $\{|e_k\rangle\}_{k=0}^{d-1}$ is **orthonormal** if $\langle e_j|e_k\rangle = \delta_{jk}$ (1 when $j = k$, 0 otherwise).
- **Global Phase vs. Relative Phase:** Multiplying an entire ket by $e^{i\gamma}$ introduces a **global phase** with zero observable effect. In a multi-term expansion $\alpha|0\rangle + \beta|1\rangle$ with $\alpha,\beta \neq 0$, the angle $\varphi = \arg(\beta) - \arg(\alpha)$ is the **relative phase**, which alters interference and measurement probabilities in rotated bases [nielsen_chuang_2010, mit_ocw_804_2016].
- **Pure State vs. Mixed State:** A **pure state** is described by a single state vector $|\psi\rangle$ (or rank-1 density operator $\rho = |\psi\rangle\langle\psi|$ with $\mathrm{Tr}(\rho^2) = 1$). A **mixed state** represents a classical statistical ensemble $\{(p_j, |\psi_j\rangle)\}$ or a subsystem of an entangled pair, described by a density operator $\rho = \sum_j p_j |\psi_j\rangle\langle\psi_j|$ with $\mathrm{Tr}(\rho) = 1$ and $\mathrm{Tr}(\rho^2) < 1$ [griffiths_schroeter_2018, preskill_ph219].

## 5. Mathematical Background

Because linear algebra and complex numbers are introduced locally in this module, we summarize the minimal arithmetic required. A **complex number** has the form $z = x + iy$ with real part $x = \mathrm{Re}(z) \in \mathbb{R}$, imaginary part $y = \mathrm{Im}(z) \in \mathbb{R}$, and $i^2 = -1$. Its **complex conjugate** is $z^* = x - iy$, and its **modulus squared** is $|z|^2 = z^* z = x^2 + y^2 \ge 0$. Every nonzero complex number admits the polar representation $z = r e^{i\phi} = r(\cos\phi + i\sin\phi)$, where $r = |z| = \sqrt{x^2 + y^2}$ and $\phi = \arg(z) \in (-\pi, \pi]$.

In Dirac's bra-ket notation [dirac_1939], a $d$-dimensional state ket $|\psi\rangle$ and its dual bra $\langle\psi|$ are written in the computational basis as
$$|\psi\rangle = \begin{pmatrix} c_0 \\ c_1 \\ \vdots \\ c_{d-1} \end{pmatrix}, \qquad \langle\psi| = \begin{pmatrix} c_0^* & c_1^* & \cdots & c_{d-1}^* \end{pmatrix}.$$
The **Dirac inner product** follows the physics convention (conjugate-linear in the left/bra argument and linear in the right/ket argument) [griffiths_schroeter_2018, shankar_1994]:
$$\langle\phi|\psi\rangle = \sum_{k=0}^{d-1} \phi_k^* \psi_k, \qquad \langle\psi|\phi\rangle = \langle\phi|\psi\rangle^*.$$
Complex conjugation in the bra slot is indispensable: without it, $(1, i)^T$ would have dot product $1^2 + i^2 = 0$ despite being a nonzero vector. With conjugation, the Euclidean norm $\|\psi\| = \sqrt{\langle\psi|\psi\rangle} = \sqrt{\sum_k |c_k|^2}$ is strictly positive for every nonzero vector, and vanishes if and only if $|\psi\rangle = \mathbf{0}$.

## 6. Fundamental Principles

1. **State-Space Postulate:** Associated with any isolated physical system is a complex Hilbert space $\mathcal{H}$; at any instant, a pure state of the system is completely specified by a unit vector $|\psi\rangle \in \mathcal{H}$ up to a global phase [nielsen_chuang_2010, shankar_1994].
2. **Normalization Principle:** Every valid pure state must satisfy $\langle\psi|\psi\rangle = \sum_k |c_k|^2 = 1$ so that probabilities summed over any complete orthonormal basis equal unity [born_1926, griffiths_schroeter_2018]. The zero vector $\mathbf{0}$ has norm 0 and cannot represent any physical state.
3. **Why Quantum States Are Not Classical Probability Vectors:** A classical probabilistic state over $\{0,1\}$ is a real vector $(p_0, p_1)^T$ with $p_k \ge 0$ and $p_0 + p_1 = 1$ (an $L^1$-normalized simplex). A quantum state vector $(c_0, c_1)^T$ has complex entries satisfying $|c_0|^2 + |c_1|^2 = 1$ (an $L^2$-normalized complex sphere) [watrous_ibm_bqi_2025]. Two distinct pure states such as $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$ and $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$ produce identical computational-basis probabilities (1/2, 1/2), yet they are orthogonal ($\langle +|-\rangle = 0$) and yield opposite deterministic outcomes when measured in a rotated basis.
4. **Pure vs. Mixed Distinction:** A classical 50/50 coin-flip mixture of $|0\rangle$ and $|1\rangle$ is represented by $\rho_{\text{mix}} = \frac{1}{2}|0\rangle\langle 0| + \frac{1}{2}|1\rangle\langle 1| = \frac{1}{2}I$ ($\mathrm{Tr}(\rho_{\text{mix}}^2) = 1/2$), whereas the pure state $|+\rangle$ has $\rho_+ = |+\rangle\langle +| = \frac{1}{2}\begin{pmatrix}1 & 1 \\ 1 & 1\end{pmatrix}$ ($\mathrm{Tr}(\rho_+^2) = 1$). The off-diagonal entries encode phase coherence absent from classical ignorance [preskill_ph219].

## 7. Relevant Equations

- **Basis expansion:** $|\psi\rangle = \sum_{k=0}^{d-1} c_k |k\rangle$, where $c_k = \langle k|\psi\rangle \in \mathbb{C}$ (dimensionless probability amplitude).
- **Inner product and norm:** $\langle\phi|\psi\rangle = \sum_{k=0}^{d-1} \phi_k^* \psi_k$ and $\|\psi\| = \sqrt{\langle\psi|\psi\rangle}$.
- **Normalization condition:** $\sum_{k=0}^{d-1} |c_k|^2 = 1$, where $p_k = |c_k|^2$ is the dimensionless computational-basis probability.
- **State normalization map (for $|\tilde{\psi}\rangle \neq \mathbf{0}$):** $|\psi\rangle = \frac{|\tilde{\psi}\rangle}{\sqrt{\langle\tilde{\psi}|\tilde{\psi}\rangle}}$.
- **Global phase equivalence:** $|\psi'\rangle = e^{i\gamma}|\psi\rangle \implies |\langle\phi|\psi'\rangle|^2 = |e^{i\gamma}|^2 |\langle\phi|\psi\rangle|^2 = |\langle\phi|\psi\rangle|^2$.
- **Relative phase (single two-level state, $\alpha,\beta \neq 0$):** $\varphi = \arg(\beta\alpha^*) = \arg(\beta) - \arg(\alpha) \in (-\pi, \pi]$.

## 8. Quantum Information Connections

In quantum information science, a finite-dimensional quantum state vector in $\mathbb{C}^2$ is the mathematical foundation of the **qubit**, while $\mathbb{C}^4$ models two-qubit registers [nielsen_chuang_2010, watrous_ibm_bqi_2025]. Orthogonality directly governs **perfect distinguishability**: two pure states $|\phi\rangle$ and $|\psi\rangle$ can be distinguished with certainty in a single measurement if and only if $\langle\phi|\psi\rangle = 0$ [nielsen_chuang_2010, watrous_ibm_bqi_2025]. Furthermore, the complex vector-space structure enables reversible unitary transformations (quantum gates) and interference-based algorithms that have no counterpart in classical stochastic matrices acting on $L^1$ probability vectors.

## 9. Worked Examples

### Example 1: Normalizing a Complex State Vector and Extracting Probabilities
Consider the unnormalized ket $|\tilde{\psi}\rangle = 3|0\rangle + 4i|1\rangle = (3, 4i)^T$.
1. Compute the squared norm: $\langle\tilde{\psi}|\tilde{\psi}\rangle = |3|^2 + |4i|^2 = 9 + 16 = 25$, so $\|\tilde{\psi}\| = 5$.
2. Normalize: $|\psi\rangle = \frac{1}{5}(3, 4i)^T = \frac{3}{5}|0\rangle + \frac{4i}{5}|1\rangle = (0.6, 0.8i)^T$.
3. Verify normalization and basis probabilities: $P(0) = |0.6|^2 = 0.36$, $P(1) = |0.8i|^2 = 0.64$, and $0.36 + 0.64 = 1.0$.
4. Compute relative phase: $\alpha = 0.6$ ($\arg\alpha = 0$), $\beta = 0.8i$ ($\arg\beta = \pi/2$), so $\varphi = \pi/2$ rad.

### Example 2: Complex Conjugation in Inner Products and Orthogonality
Let $|\phi\rangle = (i, 1)^T/\sqrt{2}$ and $|\psi\rangle = (1, i)^T/\sqrt{2}$. Taking the bra $\langle\phi| = (-i, 1)/\sqrt{2}$,
$$\langle\phi|\psi\rangle = \frac{1}{2}\big((-i)(1) + (1)(i)\big) = \frac{-i + i}{2} = 0.$$
Thus $|\phi\rangle$ and $|\psi\rangle$ are orthogonal, whereas omitting complex conjugation would erroneously give $i \neq 0$.

### Example 3: Pure-State Purity vs. Mixed-State Purity
For pure state $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$, $\rho_+ = \begin{pmatrix}0.5 & 0.5 \\ 0.5 & 0.5\end{pmatrix}$ satisfies $\rho_+^2 = \rho_+$, giving purity $\mathrm{Tr}(\rho_+^2) = 1.0$. For the classical 50/50 mixture $\rho_{\text{mix}} = \begin{pmatrix}0.5 & 0 \\ 0 & 0.5\end{pmatrix}$, $\rho_{\text{mix}}^2 = \begin{pmatrix}0.25 & 0 \\ 0 & 0.25\end{pmatrix}$, giving purity $\mathrm{Tr}(\rho_{\text{mix}}^2) = 0.5 < 1$.

## 10. Assumptions

- Systems are modeled as closed, isolated, finite-dimensional quantum systems ($\mathcal{H} = \mathbb{C}^2$ or $\mathbb{C}^4$).
- Pure states are normalized to unit length within numerical tolerance (`1e-9` default in computational validation).
- The inner product uses the physics convention (conjugate-linear in the first slot, linear in the second).
- Computational basis states are ordered lexicographically: $\{|0\rangle, |1\rangle\}$ for $d = 2$ and $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$ for $d = 4$.

## 11. Experimental Context

Discrete finite-dimensional quantum states are not merely mathematical abstractions. In addition to Stern–Gerlach spin-1/2 deflections of silver atoms [gerlach_stern_1922], two-level quantum state descriptions accurately model photon polarization states (horizontal/vertical or circular), hyperfine ground-state levels of trapped ions, nitrogen-vacancy electron spins in diamond, and the two lowest energy eigenstates of superconducting transmon circuits [nielsen_chuang_2010, griffiths_schroeter_2018]. In all real experiments, however, states are prepared with finite fidelity and interact weakly with external environments, making pure state vectors an idealized approximation to laboratory density operators.

## 12. Common Misconceptions

- **Misconception 1: "A quantum state vector is just a classical probability distribution in disguise."** *Correction:* Classical distributions contain only non-negative real numbers and cannot exhibit destructive interference; complex amplitudes and relative phases yield measurably different statistics across bases [mit_ocw_804_2016, watrous_ibm_bqi_2025].
- **Misconception 2: "Global phase and relative phase are equally unobservable."** *Correction:* Global phase $e^{i\gamma}$ cancels out of every inner-product modulus squared and expectation value, whereas relative phase $\varphi$ between components directly controls interference and rotated-basis outcomes [nielsen_chuang_2010].
- **Misconception 3: "The zero vector represents the ground state $|0\rangle$."** *Correction:* $|0\rangle = (1,0)^T$ is a unit vector of norm 1 representing a physical basis state (such as the ground level), whereas the zero vector $\mathbf{0} = (0,0)^T$ has norm 0 and corresponds to no physical state.
- **Misconception 4: "Quantum states imply classical objects like spinning marbles."** *Correction:* Classical analogies (such as tiny spinning spheres for spin-1/2) fail because two-level quantum states live in a complex Hilbert space rather than classical three-dimensional phase space [griffiths_schroeter_2018].

## 13. Limitations

- **Finite-Dimensional Scope:** Continuous degrees of freedom (such as position wave functions $\psi(x) \in L^2(\mathbb{R})$) require infinite-dimensional Hilbert spaces, integration, and domain considerations for unbounded operators [shankar_1994, griffiths_schroeter_2018].
- **Pure-State Idealization:** Open quantum systems undergoing decoherence or thermalization require the full density-operator formalism rather than single state vectors [preskill_ph219].
- **Numerical Precision:** Floating-point representations in IEEE 754 binary64 arithmetic suffer from rounding (machine epsilon ~2.22e-16) and potential underflow/overflow when squaring extreme amplitudes; `examples.py` mitigates overflow/underflow during norm computation using `math.hypot`.
- **Interpretational Boundary:** Whether $|\psi\rangle$ represents an objective physical field (ontic) or an agent's state of knowledge/belief (epistemic) is a subject of ongoing foundational debate, whereas the mathematical Hilbert-space rules for predicting measurement statistics are universally agreed upon [preskill_ph219].

## 14. Connections to Related Disciplines

- **Chemistry (`chemistry.fundamentals.atomic-structure`):** Stationary electronic states of atoms (such as the 1s, 2s, 2p orbitals of hydrogen) are orthogonal energy eigenstates in an infinite-dimensional Hilbert space; discrete transitions between such states produce atomic emission and absorption line spectra [griffiths_schroeter_2018].
- **Mathematics (`math.probability.discrete-intro`):** Normalized squared moduli $|c_k|^2$ satisfy the Kolmogorov axioms of a discrete probability distribution ($p_k \ge 0$, $\sum_k p_k = 1$) once a measurement basis is fixed.
- **Physics:** State vectors unify mechanics, electromagnetism, and statistical physics at microscopic scales, generalizing classical phase-space points to rays in Hilbert space [shankar_1994].

## 15. References

Inline citations throughout this document correspond to verified entries in `references.bib`: [griffiths_schroeter_2018], [nielsen_chuang_2010], [shankar_1994], [preskill_ph219], [mit_ocw_804_2016], [watrous_ibm_bqi_2025], [dirac_1939], [born_1926], and [gerlach_stern_1922].

## 16. Summary

A pure quantum state of an idealized finite-dimensional system is represented by a normalized complex column vector $|\psi\rangle \in \mathbb{C}^d$ (defined up to an unobservable global phase $e^{i\gamma}$) whose components are dimensionless probability amplitudes. Inner products incorporate complex conjugation in the bra slot, orthogonality characterizes perfectly distinguishable states, squared moduli determine basis probabilities via the Born rule, and relative phases separate coherent pure states from classical probability mixtures.
