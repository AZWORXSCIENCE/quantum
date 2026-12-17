# Derivations: Qubits

- **Concept ID:** `quantum.fundamentals.qubits` | **Version:** `0.1.0`
- **Conventions:** Single-qubit basis $\{|0\rangle, |1\rangle\}$; Bloch angles $\theta \in [0,\pi]$, $\phi \in [0, 2\pi)$; two-qubit big-endian basis $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$.

## Derivation 1: Canonical Bloch Parameterization of a Pure Single Qubit

### Starting Assumptions
Let $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle \in \mathbb{C}^2$ satisfy normalization $|\alpha|^2 + |\beta|^2 = 1$, with physical states identified up to global phase $e^{i\gamma}$ [nielsen_chuang_2010, preskill_ph219].

### Step-by-Step Derivation
Write both amplitudes in polar form: $\alpha = r_0 e^{i\gamma_0}$ and $\beta = r_1 e^{i\gamma_1}$ with $r_0, r_1 \ge 0$ and $r_0^2 + r_1^2 = 1$. Because $r_0, r_1 \in [0,1]$ lie on the first-quadrant unit circle, there exists a unique angle $\theta/2 \in [0, \pi/2]$ (hence $\theta \in [0, \pi]$) such that:
$$r_0 = \cos\!\left(\frac{\theta}{2}\right), \qquad r_1 = \sin\!\left(\frac{\theta}{2}\right).$$
Factoring out the global phase $e^{i\gamma_0}$ and setting $\phi = (\gamma_1 - \gamma_0) \bmod 2\pi \in [0, 2\pi)$ gives:
$$|\psi\rangle = e^{i\gamma_0}\left[\cos\!\left(\frac{\theta}{2}\right)|0\rangle + e^{i\phi}\sin\!\left(\frac{\theta}{2}\right)|1\rangle\right] \sim \cos\!\left(\frac{\theta}{2}\right)|0\rangle + e^{i\phi}\sin\!\left(\frac{\theta}{2}\right)|1\rangle.$$

### Physical Interpretation and Limitations
The half-angle $\theta/2$ ensures $\theta$ spans $[0,\pi]$ once without double-covering the sphere. At $\theta = 0$ ($|0\rangle$) and $\theta = \pi$ ($|1\rangle$), either $\sin(\theta/2) = 0$ or $\cos(\theta/2) = 0$, making $\phi$ physically irrelevant and mathematically degenerate.

## Derivation 2: Equivalence of Bloch Vector Coordinates and Pauli Expectation Values

### Starting Assumptions
Use $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ ($|\alpha|^2 + |\beta|^2 = 1$) and Pauli matrices $X, Y, Z$ [nielsen_chuang_2010, bloch_1946].

### Step-by-Step Derivation
Evaluate each expectation value explicitly:
1. **Pauli-$X$:**
$$\langle X\rangle = \begin{pmatrix}\alpha^* & \beta^*\end{pmatrix}\begin{pmatrix}0 & 1\\ 1 & 0\end{pmatrix}\begin{pmatrix}\alpha \\ \beta\end{pmatrix} = \alpha^*\beta + \beta^*\alpha = 2\,\mathrm{Re}(\alpha^*\beta) \equiv r_x.$$
2. **Pauli-$Y$:**
$$\langle Y\rangle = \begin{pmatrix}\alpha^* & \beta^*\end{pmatrix}\begin{pmatrix}0 & -i\\ i & 0\end{pmatrix}\begin{pmatrix}\alpha \\ \beta\end{pmatrix} = -i\alpha^*\beta + i\beta^*\alpha = \frac{\alpha^*\beta - (\alpha^*\beta)^*}{i} = 2\,\mathrm{Im}(\alpha^*\beta) \equiv r_y.$$
3. **Pauli-$Z$:**
$$\langle Z\rangle = \begin{pmatrix}\alpha^* & \beta^*\end{pmatrix}\begin{pmatrix}1 & 0\\ 0 & -1\end{pmatrix}\begin{pmatrix}\alpha \\ \beta\end{pmatrix} = |\alpha|^2 - |\beta|^2 \equiv r_z.$$

Substituting $\alpha = \cos(\theta/2)$ and $\beta = e^{i\phi}\sin(\theta/2)$ yields $\alpha^*\beta = \frac{1}{2}\sin\theta\, e^{i\phi}$, whence:
$$r_x = \sin\theta\cos\phi, \qquad r_y = \sin\theta\sin\phi, \qquad r_z = \cos^2(\theta/2) - \sin^2(\theta/2) = \cos\theta.$$
Computing the Euclidean length squared directly from $(\alpha, \beta)$ confirms pure-state unit radius:
$$r_x^2 + r_y^2 + r_z^2 = 4|\alpha^*\beta|^2 + (|\alpha|^2 - |\beta|^2)^2 = 4|\alpha|^2|\beta|^2 + |\alpha|^4 - 2|\alpha|^2|\beta|^2 + |\beta|^4 = (|\alpha|^2 + |\beta|^2)^2 = 1.$$

### Physical Interpretation and Limitations
The identity $\|\vec{r}\| = 1$ holds exclusively for pure single-qubit states; mixed states satisfy $\|\vec{r}\| < 1$ inside the Bloch ball.

## Derivation 3: Preservation of Normalization Under Two-Qubit Tensor Product

### Starting Assumptions
Let $|\psi_A\rangle = a_0|0\rangle + a_1|1\rangle$ and $|\psi_B\rangle = b_0|0\rangle + b_1|1\rangle$ be normalized single-qubit states ($|a_0|^2+|a_1|^2 = 1$, $|b_0|^2+|b_1|^2 = 1$) [watrous_ibm_bqi_2025, nielsen_chuang_2010].

### Step-by-Step Derivation
Form $|\Psi_{AB}\rangle = |\psi_A\rangle \otimes |\psi_B\rangle = (a_0 b_0, a_0 b_1, a_1 b_0, a_1 b_1)^T$ in big-endian basis $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$. Its squared norm factorizes cleanly:
$$\langle\Psi_{AB}|\Psi_{AB}\rangle = |a_0 b_0|^2 + |a_0 b_1|^2 + |a_1 b_0|^2 + |a_1 b_1|^2 = (|a_0|^2 + |a_1|^2)(|b_0|^2 + |b_1|^2) = 1 \cdot 1 = 1.$$
Similarly, for two product states, the inner product factorizes: $\langle\phi_A\phi_B|\psi_A\psi_B\rangle = \langle\phi_A|\psi_A\rangle\langle\phi_B|\psi_B\rangle$.

### Physical Interpretation and Limitations
Joint basis probabilities of a product state factorize as $P(x, y) = |a_x|^2 |b_y|^2 = P_A(x)P_B(y)$, expressing statistical independence. General states in $\mathbb{C}^4$ need not factorize—leading directly to entanglement (Concept 06).

## Supporting References

[nielsen_chuang_2010], [preskill_ph219], [watrous_ibm_bqi_2025], [bloch_1946], [schumacher_1995], [holevo_1973], [wootters_zurek_1982].
