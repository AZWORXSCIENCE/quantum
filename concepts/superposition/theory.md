# Superposition

## 1. Concept Identity and Version

- **Concept ID:** `quantum.fundamentals.superposition`
- **Title:** Superposition
- **Domain:** `quantum`
- **Level:** `beginner`
- **Version:** `0.1.0`
- **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (draft-active; pending independent human scientific review)
- **Prerequisites:** `quantum.fundamentals.quantum-states`, `math.geometry.vectors-2d`

## 2. Introduction

The **principle of superposition** is the direct physical consequence of the linear vector-space structure of quantum mechanics: whenever $|\psi_1\rangle$ and $|\psi_2\rangle$ are valid quantum states of a system, any normalized complex linear combination $c_1|\psi_1\rangle + c_2|\psi_2\rangle$ (provided the combination is not the zero vector) is also a valid quantum state of that system [shankar_1994, mit_ocw_804_2016, watrous_ibm_bqi_2025]. Unlike classical waves in a continuous medium, quantum superposition operates on complex probability amplitudes rather than physical displacements of matter, producing **quantum interference** in measurement statistics even for a single isolated particle [tonomura_et_al_1989].

## 3. Physical Motivation

Why did physicists abandon classical trajectories in favor of linear amplitude combinations? In single-particle double-slit and Mach–Zehnder interferometry experiments, particles arrive at detectors one at a time as localized clicks, yet the accumulated spatial distribution exhibits dark fringes where the arrival probability drops to zero—even though either individual path alone produces nonzero clicks at those locations [shankar_1994, mit_ocw_804_2016, tonomura_et_al_1989]. Because non-negative classical probabilities can only add ($P_1 + P_2 \ge P_1$), classical probability theory cannot produce zero probability by opening a second path. Adding complex amplitudes first ($\psi_{\text{tot}} = c_1\psi_1 + c_2\psi_2$) and squaring afterward ($|\psi_{\text{tot}}|^2$) introduces a cross-term that can be positive (**constructive interference**) or negative (**destructive interference**) depending on relative phase.

## 4. Scientific Definitions

- **Superposition:** A linear combination $|\psi\rangle = \sum_k c_k |\psi_k\rangle$ of quantum state vectors with complex coefficients $c_k \in \mathbb{C}$ [watrous_ibm_bqi_2025].
- **Basis Dependence:** Whether a state is described as a "basis state" or a "superposition" depends entirely on the chosen orthonormal basis [griffiths_schroeter_2018, nielsen_chuang_2010]. For instance, $|0\rangle$ is a single basis state in the computational ($Z$) basis $\{|0\rangle, |1\rangle\}$, yet is an equal superposition $|0\rangle = \frac{1}{\sqrt{2}}(|+\rangle + |-\rangle)$ in the Hadamard ($X$) basis $\{|+\rangle, |-\rangle\}$.
- **Coherent Superposition:** A pure quantum state preserving a definite relative phase between amplitudes, enabling observable interference in rotated bases [preskill_ph219].
- **Classical Uncertainty (Incoherent Mixture):** Statistical ignorance about which definite state was prepared (e.g., $|0\rangle$ with probability $|\alpha|^2$ or $|1\rangle$ with probability $|\beta|^2$), where relative phase is absent and interference terms vanish [preskill_ph219].
- **Constructive and Destructive Interference:** Enhancement ($\mathrm{Re}(c_1^*c_2\langle\psi_1|\psi_2\rangle) > 0$) or suppression ($\mathrm{Re}(c_1^*c_2\langle\psi_1|\psi_2\rangle) < 0$) of squared norm or outcome probability caused by complex amplitude addition.

## 5. Mathematical Background

In two-dimensional Euclidean geometry (`math.geometry.vectors-2d`), any vector $\vec{v}$ can be decomposed along orthogonal axes $\hat{e}_1, \hat{e}_2$, or equivalently along axes rotated by 45°; rotating the coordinate frame changes the components without altering the geometric vector. Quantum superposition generalizes this vector-addition structure from $\mathbb{R}^2$ to $\mathbb{C}^2$ (and $\mathbb{C}^4$).

Two canonical orthonormal bases of $\mathbb{C}^2$ illustrate basis dependence and phase interference:
- **Computational ($Z$) basis:** $|0\rangle = (1,0)^T$, $|1\rangle = (0,1)^T$.
- **Hadamard ($X$) basis:** $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$, $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$.

Any normalized single-qubit superposition can be parameterized (up to an unobservable global phase) by real angles $\theta \in [0,\pi]$ and $\varphi \in [0, 2\pi)$:
$$|\psi(\theta,\varphi)\rangle = \cos\!\left(\frac{\theta}{2}\right)|0\rangle + e^{i\varphi}\sin\!\left(\frac{\theta}{2}\right)|1\rangle.$$

## 6. Fundamental Principles

1. **Linearity and Closure:** The set of pure states (together with $\mathbf{0}$) forms a complex vector space; any nonzero linear combination can be renormalized into a valid pure state [shankar_1994, nielsen_chuang_2010].
2. **Orthogonal vs. Nonorthogonal Normalization:** When combining orthogonal normalized states ($\langle\psi_1|\psi_2\rangle = 0$), normalization requires simply $|c_1|^2 + |c_2|^2 = 1$. When combining nonorthogonal states ($\langle\psi_1|\psi_2\rangle \neq 0$), the cross-term $2\,\mathrm{Re}(c_1^* c_2 \langle\psi_1|\psi_2\rangle)$ alters the total norm squared, and complete destructive cancellation to the zero vector is possible if the states are linearly dependent.
3. **Coherent Superposition vs. Classical Mixture:** Consider $|\psi_\varphi\rangle = \frac{1}{\sqrt{2}}(|0\rangle + e^{i\varphi}|1\rangle)$. Measured in the $Z$-basis, $P(0) = P(1) = 1/2$ for every $\varphi$—indistinguishable from a classical 50/50 mixture of $|0\rangle$ and $|1\rangle$. Measured in the $X$-basis, however, the coherent superposition yields $P_{\text{coh}}(+) = \frac{1}{2}(1 + \cos\varphi)$ and $P_{\text{coh}}(-) = \frac{1}{2}(1 - \cos\varphi)$, whereas the classical mixture yields $P_{\text{class}}(+) = P_{\text{class}}(-) = 1/2$ for all $\varphi$ [preskill_ph219, watrous_ibm_bqi_2025].
4. **No Unlimited Information Storage:** Although $\theta$ and $\varphi$ are continuous real parameters, a single superposed qubit cannot deliver an unlimited number of classical bits upon measurement. By Holevo's theorem, at most 1 bit of accessible classical information can be extracted from a single qubit without pre-shared entanglement [holevo_1973, nielsen_chuang_2010].

## 7. Relevant Equations

- **General binary superposition:** $|\psi\rangle = c_1|\psi_1\rangle + c_2|\psi_2\rangle$.
- **General squared-norm expansion:** $\|c_1|\psi_1\rangle + c_2|\psi_2\rangle\|^2 = |c_1|^2\|\psi_1\|^2 + |c_2|^2\|\psi_2\|^2 + 2\,\mathrm{Re}(c_1^* c_2 \langle\psi_1|\psi_2\rangle)$.
- **Basis change ($Z \to X$):** $c_+ = \langle +|\psi\rangle = \frac{\alpha + \beta}{\sqrt{2}}$ and $c_- = \langle -|\psi\rangle = \frac{\alpha - \beta}{\sqrt{2}}$.
- **Interference formula in the $X$-basis:** $P(+) = \frac{1}{2}(|\alpha|^2 + |\beta|^2) + \mathrm{Re}(\alpha^*\beta)$ and $P(-) = \frac{1}{2}(|\alpha|^2 + |\beta|^2) - \mathrm{Re}(\alpha^*\beta)$.

## 8. Quantum Information Connections

Quantum algorithms rely on coherent superposition combined with relative-phase manipulation so that undesired computational paths interfere destructively while target solutions interfere constructively [nielsen_chuang_2010, watrous_ibm_bqi_2025]. Superposition alone does not confer automatic computational speedup; without phase-sensitive interference prior to measurement, sampling a uniform superposition merely reproduces classical random sampling.

## 9. Worked Examples

### Example 1: Role of Relative Phase in $X$-Basis Interference
Take $|\psi_\varphi\rangle = \frac{1}{\sqrt{2}}(|0\rangle + e^{i\varphi}|1\rangle)$, so $\alpha = 1/\sqrt{2}$, $\beta = e^{i\varphi}/\sqrt{2}$, and $\mathrm{Re}(\alpha^*\beta) = \frac{1}{2}\cos\varphi$.

| Relative Phase $\varphi$ | State Vector | Interference Term $\mathrm{Re}(\alpha^*\beta)$ | Coherent $P(+)$ | Coherent $P(-)$ | Classical Mixture $P(+)$ |
| :--- | :--- | :---: | :---: | :---: | :---: |
| 0 | $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$ | +0.50 | 1.00 | 0.00 | 0.50 |
| $\pi/3$ | $\frac{1}{\sqrt{2}}(|0\rangle + e^{i\pi/3}|1\rangle)$ | +0.25 | 0.75 | 0.25 | 0.50 |
| $\pi/2$ | $|+i\rangle = \frac{1}{\sqrt{2}}(|0\rangle + i|1\rangle)$ | 0.00 | 0.50 | 0.50 | 0.50 |
| $\pi$ | $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)$ | -0.50 | 0.00 | 1.00 | 0.50 |

Notice that multiplying $|+\rangle$ by global phase $i$ gives $(i/\sqrt{2})|0\rangle + (i/\sqrt{2})|1\rangle$, for which $\mathrm{Re}((-i/\sqrt{2})(i/\sqrt{2})) = +0.50$, leaving $P(+) = 1$ and $P(-) = 0$ strictly unchanged.

### Example 2: Normalization of a Nonorthogonal Superposition
Superpose the nonorthogonal unit vectors $|\psi_1\rangle = |0\rangle$ and $|\psi_2\rangle = |+\rangle$ with $c_1 = c_2 = 1$:
$$|\tilde{\psi}\rangle = |0\rangle + |+\rangle = \left(1 + \frac{1}{\sqrt{2}}\right)|0\rangle + \frac{1}{\sqrt{2}}|1\rangle.$$
Because $\langle 0|+\rangle = 1/\sqrt{2} \neq 0$, the squared norm is:
$$\|\tilde{\psi}\|^2 = 1 + 1 + 2\,\mathrm{Re}\!\left(\frac{1}{\sqrt{2}}\right) = 2 + \sqrt{2} \approx 3.414213562373.$$
Dividing by $\sqrt{2 + \sqrt{2}}$ yields $|\psi\rangle = \cos(\pi/8)|0\rangle + \sin(\pi/8)|1\rangle \approx 0.923880|0\rangle + 0.382683|1\rangle$, with $P(0) \approx 0.853553$ and $P(1) \approx 0.146447$ ($P(0)+P(1)=1$).

## 10. Assumptions

- Perfect phase coherence (zero dephasing or environmental entanglement).
- Ideal finite-dimensional Hilbert spaces $\mathbb{C}^2$ and $\mathbb{C}^4$.
- Linear combinations yielding the zero vector are excluded from physical state normalization.

## 11. Experimental Context

In 1989, Tonomura and collaborators used a field-emission electron microscope equipped with an electron biprism and a position-sensitive single-electron detector to record electrons traversing an interferometer strictly one at a time [tonomura_et_al_1989]. Individual detections appeared as random dots, yet after tens of thousands of single-electron arrivals, unmistakable interference fringes emerged—demonstrating directly that interference arises from the superposition of single-particle probability amplitudes rather than collisions among multiple electrons [tonomura_et_al_1989, mit_ocw_804_2016].

## 12. Common Misconceptions

- **Misconception 1: "A qubit in superposition is simultaneously in classical state 0 and classical state 1, allowing us to observe both at once."** *Correction:* A superposition is a single definite quantum state vector; any projective measurement yields a single classical outcome (either 0 or 1), never both simultaneously [nielsen_chuang_2010, watrous_ibm_bqi_2025].
- **Misconception 2: "Superposition allows one qubit to store infinite classical data in its continuous amplitudes."** *Correction:* Measurement destroys the state and returns at most 1 classical bit per qubit (Holevo bound) [holevo_1973, nielsen_chuang_2010].
- **Misconception 3: "Superposition means we merely do not know whether the system is 0 or 1."** *Correction:* Classical ignorance produces an incoherent mixture with no interference term, whereas coherent superposition produces phase-dependent interference verifiable in rotated measurement bases [preskill_ph219].
- **Misconception 4: "Superposition is an intrinsic property of certain 'special' states."** *Correction:* Superposition is basis-dependent; every pure state is a basis state in some orthonormal basis and a superposition in infinitely many other bases [griffiths_schroeter_2018].

## 13. Limitations

- **Decoherence:** Coupling between a physical system and its environment suppresses off-diagonal coherence terms, transforming coherent superpositions into effective local mixtures over characteristic dephasing times [preskill_ph219].
- **Interpretational Plurality:** While the mathematical rule of amplitude addition and interference is empirically settled, ontological accounts of what a system is "doing" prior to measurement differ across interpretations (Copenhagen, Everett/Many-Worlds, de Broglie–Bohm, QBism).

## 14. Connections to Related Disciplines

- **Mathematics (`math.geometry.vectors-2d`):** Superposition generalizes vector decomposition and change of orthonormal axes from $\mathbb{R}^2$ to $\mathbb{C}^2$.
- **Chemistry:** Hybrid atomic orbitals and molecular orbitals (linear combinations of atomic orbitals, LCAO) apply quantum superposition to electron wave functions, governing chemical bonding and molecular geometry [griffiths_schroeter_2018].
- **Physics:** Optical interferometry (Mach–Zehnder) and matter-wave diffraction share the mathematical structure of complex linear superposition [mit_ocw_804_2016].

## 15. References

[griffiths_schroeter_2018], [nielsen_chuang_2010], [shankar_1994], [preskill_ph219], [mit_ocw_804_2016], [watrous_ibm_bqi_2025], [tonomura_et_al_1989], and [holevo_1973].

## 16. Summary

Superposition expresses the linearity of quantum state spaces: normalized complex linear combinations of valid states define new valid states whose relative phases govern constructive and destructive interference. Unlike classical uncertainty, coherent superposition yields basis-dependent interference patterns verified in single-particle experiments, yet remains strictly bounded in accessible classical information upon measurement.
