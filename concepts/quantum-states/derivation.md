# Derivations: Quantum States

- **Concept ID:** `quantum.fundamentals.quantum-states` | **Version:** `0.1.0`
- **Basis & Phase Conventions:** Finite-dimensional Hilbert space $\mathcal{H} = \mathbb{C}^d$ ($d \in \{2,4\}$) with orthonormal computational basis $\{|k\rangle\}_{k=0}^{d-1}$. Inner product is conjugate-linear in the bra and linear in the ket: $\langle\phi|\psi\rangle = \sum_k \phi_k^*\psi_k$.

## Derivation 1: State-Vector Normalization Condition and Scaling Map

### Starting Assumptions
1. Postulate of state representation: a nonzero vector $|\tilde{\psi}\rangle = \sum_{k=0}^{d-1} \tilde{c}_k |k\rangle \in \mathbb{C}^d$ represents a pure quantum state up to nonzero complex scaling [nielsen_chuang_2010, shankar_1994].
2. Orthonormality of the computational basis: $\langle j|k\rangle = \delta_{jk}$.
3. Born statistical postulate: for a normalized pure state $|\psi\rangle = \sum_k c_k |k\rangle$, the probability of outcome $k$ is $P(k) = |c_k|^2$, and total probability must satisfy $\sum_{k=0}^{d-1} P(k) = 1$ [born_1926].

### Step-by-Step Derivation
Seek a positive real scaling constant $N > 0$ such that $|\psi\rangle = N|\tilde{\psi}\rangle$ is normalized. Compute the inner product $\langle\psi|\psi\rangle$ using conjugate-linearity in the bra and linearity in the ket:
$$\langle\psi|\psi\rangle = \left(\sum_{j=0}^{d-1} N^* \tilde{c}_j^* \langle j|\right)\left(\sum_{k=0}^{d-1} N \tilde{c}_k |k\rangle\right) = |N|^2 \sum_{j=0}^{d-1}\sum_{k=0}^{d-1} \tilde{c}_j^* \tilde{c}_k \langle j|k\rangle.$$
Applying basis orthonormality $\langle j|k\rangle = \delta_{jk}$ collapses the double sum to a single sum:
$$\langle\psi|\psi\rangle = |N|^2 \sum_{k=0}^{d-1} \tilde{c}_k^* \tilde{c}_k = |N|^2 \sum_{k=0}^{d-1} |\tilde{c}_k|^2 = |N|^2 \|\tilde{\psi}\|^2.$$
Imposing $\langle\psi|\psi\rangle = 1$ requires $|N|^2 \|\tilde{\psi}\|^2 = 1$. Provided $|\tilde{\psi}\rangle \neq \mathbf{0}$ (so $\|\tilde{\psi}\| > 0$), choosing the positive real root $N = 1/\|\tilde{\psi}\|$ yields:
$$|\psi\rangle = \frac{|\tilde{\psi}\rangle}{\sqrt{\sum_{k=0}^{d-1} |\tilde{c}_k|^2}}, \qquad \sum_{k=0}^{d-1} |c_k|^2 = 1.$$

### Physical Interpretation and Limitations
The factor $N$ is unique up to an arbitrary unit-modulus phase $e^{i\gamma}$, confirming that physical pure states correspond to unit rays. If $|\tilde{\psi}\rangle = \mathbf{0}$, division by zero occurs and no physical normalization exists. In continuous-variable spaces $L^2(\mathbb{R})$, sums generalize to Lebesgue integrals $\int |\psi(x)|^2 dx = 1$ [griffiths_schroeter_2018].

## Derivation 2: Hermitian Symmetry and Positivity of the Dirac Inner Product

### Starting Assumptions
Define $\langle\phi|\psi\rangle = \sum_{k=0}^{d-1} \phi_k^* \psi_k$ on $\mathbb{C}^d$ [dirac_1939, shankar_1994].

### Step-by-Step Derivation
1. **Conjugate symmetry:** Take the complex conjugate of the scalar $\langle\phi|\psi\rangle$:
$$\langle\phi|\psi\rangle^* = \left(\sum_{k=0}^{d-1} \phi_k^* \psi_k\right)^* = \sum_{k=0}^{d-1} (\phi_k^*)^* \psi_k^* = \sum_{k=0}^{d-1} \psi_k^* \phi_k = \langle\psi|\phi\rangle.$$
2. **Positive definiteness:** Set $|\phi\rangle = |\psi\rangle$ and write $\psi_k = x_k + i y_k$ ($x_k, y_k \in \mathbb{R}$):
$$\langle\psi|\psi\rangle = \sum_{k=0}^{d-1} (x_k - i y_k)(x_k + i y_k) = \sum_{k=0}^{d-1} (x_k^2 + y_k^2) \ge 0.$$
Since each term $x_k^2 + y_k^2 \ge 0$, $\langle\psi|\psi\rangle = 0$ if and only if $x_k = y_k = 0$ for every $k$, i.e., $|\psi\rangle = \mathbf{0}$.
3. **Consequence for transition probabilities:** $|\langle\phi|\psi\rangle|^2 = \langle\phi|\psi\rangle^*\langle\phi|\psi\rangle = \langle\psi|\phi\rangle\langle\phi|\psi\rangle = |\langle\psi|\phi\rangle|^2$, proving transition-probability symmetry between pure states.

### Physical Interpretation and Limitations
Complex conjugation in the bra guarantees real non-negative norms and symmetric overlap probabilities. Note that mathematics textbooks often place conjugate-linearity in the second argument instead of the first; switching conventions leaves $|\langle\phi|\psi\rangle|^2$ unchanged but conjugates the imaginary part of $\langle\phi|\psi\rangle$ [nielsen_chuang_2010].

## Derivation 3: Invariance Under Global Phase vs. Observability of Relative Phase

### Starting Assumptions
Let $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ be normalized ($|\alpha|^2 + |\beta|^2 = 1$), and let $|\phi\rangle \in \mathbb{C}^2$ be any normalized test state [nielsen_chuang_2010, mit_ocw_804_2016].

### Step-by-Step Derivation
1. **Global phase:** Define $|\psi'\rangle = e^{i\gamma}|\psi\rangle$ with $\gamma \in \mathbb{R}$. Then for every $|\phi\rangle$:
$$\langle\phi|\psi'\rangle = e^{i\gamma}\langle\phi|\psi\rangle \implies |\langle\phi|\psi'\rangle|^2 = |e^{i\gamma}|^2 |\langle\phi|\psi\rangle|^2 = (\cos^2\gamma + \sin^2\gamma)|\langle\phi|\psi\rangle|^2 = |\langle\phi|\psi\rangle|^2.$$
Likewise, for any operator $A$, $\langle\psi'|A|\psi'\rangle = e^{-i\gamma} e^{i\gamma}\langle\psi|A|\psi\rangle = \langle\psi|A|\psi\rangle$.
2. **Relative phase:** Write $\alpha = |\alpha|e^{i\gamma_0}$ and $\beta = |\beta|e^{i\gamma_1}$ with $\alpha,\beta \neq 0$, and factor out the global phase $e^{i\gamma_0}$:
$$|\psi\rangle = e^{i\gamma_0}\left(|\alpha||0\rangle + |\beta|e^{i(\gamma_1 - \gamma_0)}|1\rangle\right) = e^{i\gamma_0}\left(|\alpha||0\rangle + |\beta|e^{i\varphi}|1\rangle\right),$$
where $\varphi = \gamma_1 - \gamma_0$. Evaluating the overlap probability with $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$ gives:
$$|\langle +|\psi\rangle|^2 = \frac{1}{2}\left||\alpha| + |\beta|e^{i\varphi}\right|^2 = \frac{1}{2}\left(|\alpha|^2 + |\beta|^2 + 2|\alpha||\beta|\cos\varphi\right) = \frac{1}{2} + |\alpha||\beta|\cos\varphi.$$

### Physical Interpretation and Limitations
The global angle $\gamma$ disappears from all measurable probabilities and expectation values. By contrast, $\varphi$ enters directly via $\cos\varphi$, producing maximal probability $1/2 + |\alpha||\beta|$ when $\varphi = 0$ and minimal probability $1/2 - |\alpha||\beta|$ when $\varphi = \pi$. When $|\alpha| = 0$ or $|\beta| = 0$, the product $|\alpha||\beta|$ vanishes and the relative phase $\varphi$ is undefined.

## Supporting References

[griffiths_schroeter_2018], [nielsen_chuang_2010], [shankar_1994], [dirac_1939], [born_1926], [mit_ocw_804_2016].
