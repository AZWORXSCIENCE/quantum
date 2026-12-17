# Derivations: Superposition

- **Concept ID:** `quantum.fundamentals.superposition` | **Version:** `0.1.0`
- **Conventions:** $\mathcal{H} = \mathbb{C}^d$ ($d \in \{2,4\}$), computational basis $\{|0\rangle, |1\rangle\}$, Hadamard/$X$-basis $|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle+|1\rangle)$, $|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle-|1\rangle)$.

## Derivation 1: Normalization Condition for General (Orthogonal and Nonorthogonal) Superpositions

### Starting Assumptions
Let $|\psi_1\rangle, |\psi_2\rangle \in \mathbb{C}^d$ be arbitrary vectors (not necessarily orthogonal or unit-norm) and $c_1, c_2 \in \mathbb{C}$ [shankar_1994, griffiths_schroeter_2018]. Define $|\tilde{\psi}\rangle = c_1|\psi_1\rangle + c_2|\psi_2\rangle$.

### Step-by-Step Derivation
Compute $\langle\tilde{\psi}|\tilde{\psi}\rangle$ using conjugate-linearity in the bra and linearity in the ket:
$$\langle\tilde{\psi}|\tilde{\psi}\rangle = \left(c_1^*\langle\psi_1| + c_2^*\langle\psi_2|\right)\left(c_1|\psi_1\rangle + c_2|\psi_2\rangle\right)$$
$$= |c_1|^2\langle\psi_1|\psi_1\rangle + |c_2|^2\langle\psi_2|\psi_2\rangle + c_1^* c_2\langle\psi_1|\psi_2\rangle + c_2^* c_1\langle\psi_2|\psi_1\rangle.$$
By Hermitian symmetry of the inner product, $\langle\psi_2|\psi_1\rangle = \langle\psi_1|\psi_2\rangle^*$, so the final term is the complex conjugate of the third term:
$$c_2^* c_1 \langle\psi_2|\psi_1\rangle = \left(c_1^* c_2 \langle\psi_1|\psi_2\rangle\right)^*.$$
Using the identity $z + z^* = 2\,\mathrm{Re}(z)$ yields the general squared norm:
$$\|c_1|\psi_1\rangle + c_2|\psi_2\rangle\|^2 = |c_1|^2\|\psi_1\|^2 + |c_2|^2\|\psi_2\|^2 + 2\,\mathrm{Re}\!\left(c_1^* c_2 \langle\psi_1|\psi_2\rangle\right).$$

### Special Cases and Physical Interpretation
- **Orthonormal components** ($\|\psi_1\| = \|\psi_2\| = 1$, $\langle\psi_1|\psi_2\rangle = 0$): the interference cross-term vanishes and normalization simplifies to $|c_1|^2 + |c_2|^2 = 1$.
- **Nonorthogonal normalized components** (e.g., $|\psi_1\rangle = |0\rangle$, $|\psi_2\rangle = |+\rangle$, $\langle 0|+\rangle = 1/\sqrt{2}$): with $c_1 = c_2 = 1$, $\|\tilde{\psi}\|^2 = 2 + \sqrt{2}$, requiring normalization factor $1/\sqrt{2+\sqrt{2}}$.
- **Destructive cancellation:** If $|\psi_2\rangle = |\psi_1\rangle$ and $c_2 = -c_1$, then $2\,\mathrm{Re}(-|c_1|^2\|\psi_1\|^2) = -2|c_1|^2\|\psi_1\|^2$, yielding $\|\tilde{\psi}\|^2 = 0$; the zero vector cannot be normalized.

## Derivation 2: Phase-Dependent Interference in the $X$-Basis vs. Classical Mixture

### Starting Assumptions
Let $|\psi\rangle = \alpha|0\rangle + \beta|1\rangle$ be a normalized single-qubit pure state ($|\alpha|^2 + |\beta|^2 = 1$). Assume the Born rule $P(\pm) = |\langle\pm|\psi\rangle|^2$ [nielsen_chuang_2010, preskill_ph219].

### Step-by-Step Derivation
Compute the $X$-basis amplitudes:
$$c_+ = \langle +|\psi\rangle = \frac{1}{\sqrt{2}}(\langle 0| + \langle 1|)(\alpha|0\rangle + \beta|1\rangle) = \frac{\alpha + \beta}{\sqrt{2}}, \qquad c_- = \langle -|\psi\rangle = \frac{\alpha - \beta}{\sqrt{2}}.$$
Take the squared modulus for outcome $|+\rangle$:
$$P_{\text{coh}}(+) = |c_+|^2 = \frac{1}{2}(\alpha^* + \beta^*)(\alpha + \beta) = \frac{1}{2}\left(|\alpha|^2 + |\beta|^2 + \alpha^*\beta + \beta^*\alpha\right) = \frac{1}{2} + \mathrm{Re}(\alpha^*\beta).$$
Similarly, for outcome $|-\rangle$:
$$P_{\text{coh}}(-) = |c_-|^2 = \frac{1}{2} - \mathrm{Re}(\alpha^*\beta).$$
Note that $P_{\text{coh}}(+) + P_{\text{coh}}(-) = 1$ identically.

Now compare with a classical statistical mixture in which $|0\rangle$ is prepared with probability $p_0 = |\alpha|^2$ and $|1\rangle$ is prepared with probability $p_1 = |\beta|^2$. By the law of total probability:
$$P_{\text{class}}(+) = p_0|\langle +|0\rangle|^2 + p_1|\langle +|1\rangle|^2 = |\alpha|^2\left(\frac{1}{2}\right) + |\beta|^2\left(\frac{1}{2}\right) = \frac{1}{2}.$$
Likewise $P_{\text{class}}(-) = \frac{1}{2}$.

### Physical Interpretation and Limitations
The difference $P_{\text{coh}}(\pm) - P_{\text{class}}(\pm) = \pm\mathrm{Re}(\alpha^*\beta)$ isolates pure quantum interference. Writing $\alpha = |\alpha|e^{i\gamma_0}$ and $\beta = |\beta|e^{i\gamma_1}$ gives $\mathrm{Re}(\alpha^*\beta) = |\alpha||\beta|\cos(\gamma_1 - \gamma_0)$, proving that interference depends exclusively on the relative phase $\varphi = \gamma_1 - \gamma_0$ and is invariant under global phase. When $\varphi = \pm\pi/2$, $X$-basis interference vanishes ($\cos(\pm\pi/2) = 0$), demonstrating that distinguishing coherence from a classical mixture generally requires probing more than one measurement basis (specifically the $Y$-basis for $|\pm i\rangle$).

## Supporting References

[griffiths_schroeter_2018], [nielsen_chuang_2010], [shankar_1994], [preskill_ph219], [watrous_ibm_bqi_2025].
