# Qubits

## 1. Concept Identity and Version

- **Concept ID:** `quantum.fundamentals.qubits`
- **Title:** Qubits
- **Domain:** `quantum`
- **Level:** `intermediate`
- **Version:** `0.1.0`
- **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (draft-active; pending independent human scientific review)
- **Prerequisites:** `quantum.fundamentals.measurement`

## 2. Introduction

A **qubit** (quantum bit)—a term formally introduced in print by Benjamin Schumacher in 1995 [schumacher_1995]—is the fundamental unit of quantum information, mathematically defined as a two-level quantum system with Hilbert space $\mathcal{H} = \mathbb{C}^2$ [nielsen_chuang_2010, watrous_ibm_bqi_2025]. Whereas a classical bit occupies one of two discrete logical values `{0, 1}`, an ideal pure qubit state can be any normalized complex superposition $\alpha|0\rangle + \beta|1\rangle$, geometrically mapped onto the surface of the unit **Bloch sphere**.

## 3. Physical Motivation

Just as classical information theory abstracts away whether a bit is stored as a transistor voltage, magnetic domain, or optical pulse, quantum information theory abstracts away whether a two-level system is realized by an electron spin-1/2, photon polarization, atomic hyperfine ground states, or superconducting circuit energy levels [nielsen_chuang_2010, preskill_ph219]. Felix Bloch's 1946 analysis of nuclear spin magnetization in magnetic fields inspired the three-dimensional spherical visualization of two-level states [bloch_1946], providing an exact geometric correspondence between pure single-qubit states and unit vectors in $\mathbb{R}^3$.

## 4. Scientific Definitions

- **Classical Bit vs. Qubit:** A classical bit has discrete state set `{0, 1}` (or probabilistic state on the real interval `[0, 1]`). A pure qubit state is a unit ray in $\mathbb{C}^2$ spanned by computational basis states $|0\rangle = (1,0)^T$ and $|1\rangle = (0,1)^T$ [nielsen_chuang_2010, watrous_ibm_bqi_2025].
- **Bloch Sphere:** The unit 2-sphere $S^2 \subset \mathbb{R}^3$ whose surface points $\vec{r} = (r_x, r_y, r_z)$ ($\|\vec{r}\| = 1$) correspond bijectively to pure single-qubit rays [nielsen_chuang_2010, preskill_ph219]. Critically, **the Bloch sphere is an abstract state-space geometry**, not the physical trajectory of a particle moving in 3D space.
- **Identity and Pauli Operators:** The four 2×2 Hermitian matrices $I, X, Y, Z$ forming a basis for all 2×2 Hermitian operators on a single qubit [nielsen_chuang_2010].
- **Tensor Product ($\otimes$):** Locally introduced bilinear operation combining two single-qubit spaces $\mathbb{C}^2$ and $\mathbb{C}^2$ into the four-dimensional composite state space $\mathbb{C}^2 \otimes \mathbb{C}^2 \cong \mathbb{C}^4$ [watrous_ibm_bqi_2025, nielsen_chuang_2010].
- **Computational Basis Ordering Convention (Big-Endian):** Throughout AZWORXSCIENCE Quantum, two-qubit states are ordered lexicographically as $|00\rangle, |01\rangle, |10\rangle, |11\rangle$, where the left index denotes qubit $A$ and the right index denotes qubit $B$. (Some hardware frameworks default to little-endian ordering; explicitly stating the convention prevents transposition errors.)

## 5. Mathematical Background

### Single-Qubit Parameterization and Bloch Coordinates
Starting from $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ with $|\alpha|^2 + |\beta|^2 = 1$, factoring out the global phase of $\alpha$ leaves two real angles $\theta \in [0,\pi]$ and $\phi \in [0, 2\pi)$:
$$|\psi(\theta,\phi)\rangle = \cos\!\left(\frac{\theta}{2}\right)|0\rangle + e^{i\phi}\sin\!\left(\frac{\theta}{2}\right)|1\rangle.$$
Notice the factor $\theta/2$: orthogonal states $|0\rangle$ ($\theta = 0$) and $|1\rangle$ ($\theta = \pi$) lie 180° apart (antipodal poles `(0, 0, +1)` and `(0, 0, -1)`) on the Bloch sphere rather than 90° apart. Standard Pauli eigenstates occupy the six cardinal points:
- $Z$-axis: $|0\rangle \leftrightarrow (0,0,+1)$, $|1\rangle \leftrightarrow (0,0,-1)$.
- $X$-axis: $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle+|1\rangle) \leftrightarrow (+1,0,0)$, $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle-|1\rangle) \leftrightarrow (-1,0,0)$.
- $Y$-axis: $|+i\rangle = \frac{1}{\sqrt{2}}(|0\rangle+i|1\rangle) \leftrightarrow (0,+1,0)$, $|-i\rangle = \frac{1}{\sqrt{2}}(|0\rangle-i|1\rangle) \leftrightarrow (0,-1,0)$.

### Local Introduction to Two-Qubit Tensor Products
Given single-qubit states $|\psi_A\rangle = a_0|0\rangle + a_1|1\rangle$ and $|\psi_B\rangle = b_0|0\rangle + b_1|1\rangle$, their tensor product $|\psi_A\rangle \otimes |\psi_B\rangle$ (written compactly as $|\psi_A\psi_B\rangle$) is the four-component column vector:
$$\begin{pmatrix} a_0 \\ a_1 \end{pmatrix} \otimes \begin{pmatrix} b_0 \\ b_1 \end{pmatrix} = \begin{pmatrix} a_0 b_0 \\ a_0 b_1 \\ a_1 b_0 \\ a_1 b_1 \end{pmatrix} = a_0 b_0|00\rangle + a_0 b_1|01\rangle + a_1 b_0|10\rangle + a_1 b_1|11\rangle.$$
A general pure two-qubit state $|\Psi_{AB}\rangle = c_{00}|00\rangle + c_{01}|01\rangle + c_{10}|10\rangle + c_{11}|11\rangle$ satisfies $\sum_{x,y\in\{0,1\}} |c_{xy}|^2 = 1$. Most states in $\mathbb{C}^4$ cannot be written as a single product $|\psi_A\rangle\otimes|\psi_B\rangle$—those non-factorizable states are entangled (Concept 06).

## 6. Fundamental Principles

1. **Bloch Vector–Pauli Equivalence:** For any pure single-qubit state, the Cartesian Bloch coordinates equal the Pauli expectation values: $r_x = \langle X\rangle$, $r_y = \langle Y\rangle$, $r_z = \langle Z\rangle$, with $r_x^2 + r_y^2 + r_z^2 = 1$ and $\rho = |\psi\rangle\langle\psi| = \frac{1}{2}(I + r_x X + r_y Y + r_z Z)$ [nielsen_chuang_2010, preskill_ph219].
2. **Global Phase Invariance of the Bloch Vector:** Multiplying $|\psi\rangle$ by $e^{i\gamma}$ leaves $\alpha^*\beta$ and $|\alpha|^2 - |\beta|^2$ strictly unchanged, so every ray maps to a single unique point on $S^2$.
3. **Limits on Accessible Classical Information (Holevo Bound) and No-Cloning:** Even though specifying an arbitrary Bloch point requires two continuous real numbers $(\theta, \phi)$, Holevo's bound proves that transmitting one qubit without prior shared entanglement yields at most 1 bit of accessible classical information [holevo_1973, nielsen_chuang_2010]. Furthermore, by the Wootters–Zurek no-cloning theorem, linearity forbids building any unitary machine that duplicates an arbitrary unknown qubit state $|\psi\rangle \mapsto |\psi\rangle\otimes|\psi\rangle$ [wootters_zurek_1982].
4. **Ideal vs. Noisy Qubits:** An ideal pure qubit always sits on the surface $\|\vec{r}\| = 1$. In real physical hardware, energy relaxation ($T_1$) and dephasing ($T_2$) shrink the Bloch vector into the interior of the **Bloch ball** ($\|\vec{r}\| < 1$), corresponding to mixed states with reduced purity $\mathrm{Tr}(\rho^2) = \frac{1}{2}(1 + \|\vec{r}\|^2) < 1$ [preskill_ph219].

## 7. Relevant Equations

- **Bloch parameterization:** $|\psi\rangle = \cos(\theta/2)|0\rangle + e^{i\phi}\sin(\theta/2)|1\rangle$.
- **Bloch vector coordinates:** $r_x = 2\,\mathrm{Re}(\alpha^*\beta) = \sin\theta\cos\phi$, $r_y = 2\,\mathrm{Im}(\alpha^*\beta) = \sin\theta\sin\phi$, $r_z = |\alpha|^2 - |\beta|^2 = \cos\theta$.
- **Pauli-basis measurement probabilities:** $P(0) = \frac{1 + r_z}{2}$, $P(1) = \frac{1 - r_z}{2}$; $P(\pm) = \frac{1 \pm r_x}{2}$; $P(\pm i) = \frac{1 \pm r_y}{2}$.
- **Two-qubit tensor product:** $|\psi_A\rangle\otimes|\psi_B\rangle = (a_0 b_0, a_0 b_1, a_1 b_0, a_1 b_1)^T$.

## 8. Quantum Information Connections

Qubits serve as the computational registers for quantum circuits (Concept 05) and composite entangled resources (Concept 06). For $n$ qubits, the state space dimension scales exponentially as $2^n$ (4 for $n = 2$), reflecting tensor-product composition rather than classical Cartesian addition [nielsen_chuang_2010, schumacher_1995].

## 9. Worked Examples

### Example 1: Bloch Vector and Multi-Basis Measurement Probabilities for $(\theta, \phi) = (\pi/3, \pi/2)$
1. **State amplitudes:** $\alpha = \cos(\pi/6) = \frac{\sqrt{3}}{2} \approx 0.866025$, $\beta = e^{i\pi/2}\sin(\pi/6) = \frac{i}{2} = 0.5i$. Normalization check: $3/4 + 1/4 = 1$.
2. **Bloch coordinates:** $\alpha^*\beta = \frac{\sqrt{3}}{4}i$, so $r_x = 0$, $r_y = 2(\frac{\sqrt{3}}{4}) = \frac{\sqrt{3}}{2} \approx 0.866025$, $r_z = \frac{3}{4} - \frac{1}{4} = 0.5$. Check radius: $\sqrt{0 + 3/4 + 1/4} = 1.0$.
3. **Pauli expectations:** $\langle I\rangle = 1$, $\langle X\rangle = 0$, $\langle Y\rangle = \frac{\sqrt{3}}{2}$, $\langle Z\rangle = 0.5$.
4. **Measurement probabilities:**
  - $Z$-basis: $P(0) = 0.75$, $P(1) = 0.25$.
  - $X$-basis: $P(+) = 0.50$, $P(-) = 0.50$.
  - $Y$-basis: $P(+i) = \frac{1 + \sqrt{3}/2}{2} \approx 0.933013$, $P(-i) = \frac{1 - \sqrt{3}/2}{2} \approx 0.066987$.

### Example 2: Big-Endian Tensor Product $|0\rangle \otimes |-\rangle$
With $|\psi_A\rangle = (1, 0)^T$ and $|\psi_B\rangle = (1/\sqrt{2}, -1/\sqrt{2})^T$,
$$|0\rangle \otimes |-\rangle = \begin{pmatrix} 1\cdot(1/\sqrt{2}) \\ 1\cdot(-1/\sqrt{2}) \\ 0\cdot(1/\sqrt{2}) \\ 0\cdot(-1/\sqrt{2}) \end{pmatrix} = \frac{1}{\sqrt{2}}|00\rangle - \frac{1}{\sqrt{2}}|01\rangle.$$
Notice that swapping order ($|-\rangle \otimes |0\rangle$) yields $\frac{1}{\sqrt{2}}|00\rangle - \frac{1}{\sqrt{2}}|10\rangle$, underscoring why tensor products are non-commutative and basis ordering must always be documented.

## 10. Assumptions

- Pure two-level states ($\|\vec{r}\| = 1$) in $\mathbb{C}^2$ and composite pure states in $\mathbb{C}^4$.
- Big-endian bit ordering (`00, 01, 10, 11`).
- At the Bloch poles ($|0\rangle$ and $|1\rangle$), $\phi$ is degenerate and conventionally returned as `0.0` in `examples.py`.

## 11. Experimental Context

Physical qubit platforms include trapped atomic ions, superconducting transmon circuits, electron spins in silicon quantum dots or diamond nitrogen-vacancy centers, neutral-atom optical tweezers, and single-photon polarization/path modes [nielsen_chuang_2010]. Unlike ideal mathematical qubits, all experimental qubits experience finite coherence times, leakage into non-computational energy levels, and state-preparation and measurement (SPAM) errors.

## 12. Common Misconceptions

- **Misconception 1: "The Bloch vector shows the physical position or path of an electron moving on a sphere."** *Correction:* The Bloch sphere is an abstract projective state space ($\mathbb{CP}^1 \cong S^2$); movement on the Bloch sphere represents evolution of complex probability amplitudes, not spatial motion [nielsen_chuang_2010].
- **Misconception 2: "A single qubit can hold an encyclopedia because $\theta$ and $\phi$ have infinite decimal digits."** *Correction:* Preparation precision is physically bounded, and readout is bounded by Holevo's theorem to at most 1 accessible classical bit per unentangled qubit [holevo_1973].
- **Misconception 3: "Orthogonal states $|0\rangle$ and $|1\rangle$ are 90° apart on the Bloch sphere."** *Correction:* Because of the half-angle $\theta/2$, orthogonal states are antipodal (180° apart) on the Bloch sphere.
- **Misconception 4: "Two-qubit states can always be visualized as two separate Bloch spheres."** *Correction:* Only separable product states correspond to two individual pure Bloch vectors; entangled states require the full joint $\mathbb{C}^4$ description.

## 13. Limitations

- **Pure-State Surface Restriction:** Mixed single-qubit states occupy the interior $\|\vec{r}\| < 1$ of the Bloch ball and require density matrices rather than state vectors.
- **Pole Degeneracy and Floating-Point Clamping:** Extracting $\theta = \arccos(r_z)$ requires clamping $r_z \in [-1, 1]$ to avoid `ValueError` from floating-point overshoot (e.g., `1.0000000000000002`), and $\phi = \mathrm{atan2}(r_y, r_x)$ becomes numerically unstable near the poles where $\sqrt{r_x^2+r_y^2} \to 0$.

## 14. Connections to Related Disciplines

- **Mathematics:** Connects $\mathbb{C}^2$ projective geometry ($\mathbb{CP}^1$), spherical coordinates, Kronecker tensor products, and Pauli matrices.
- **Physics:** Directly mirrors spin-1/2 angular momentum and nuclear magnetic resonance Bloch equations [bloch_1946, griffiths_schroeter_2018].
- **Chemistry:** Two-level effective models describe nuclear spins in NMR spectroscopy and donor–acceptor electronic states in molecular systems.

## 15. References

[nielsen_chuang_2010], [preskill_ph219], [watrous_ibm_bqi_2025], [griffiths_schroeter_2018], [schumacher_1995], [bloch_1946], [holevo_1973], and [wootters_zurek_1982].

## 16. Summary

A pure qubit is a normalized two-level quantum state in $\mathbb{C}^2$ uniquely represented up to global phase by a unit Bloch vector $\vec{r} = (\langle X\rangle, \langle Y\rangle, \langle Z\rangle)$ on the Bloch sphere. Two-qubit systems live in the four-dimensional tensor-product space $\mathbb{C}^2 \otimes \mathbb{C}^2$ with explicit big-endian ordering. Despite continuous parameters, qubits remain strictly constrained by Holevo's bound, the no-cloning theorem, and—in physical hardware—environmental noise.
