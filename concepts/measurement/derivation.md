# Derivations: Measurement

- **Concept ID:** `quantum.fundamentals.measurement` | **Version:** `0.1.0`
- **Conventions:** Finite-dimensional Hilbert space $\mathcal{H} = \mathbb{C}^d$ ($d \in \{2,4\}$). The Born rule and projective state-update rule are explicitly stated as **foundational postulates**, not derived from classical probability.

## Derivation 1: Reality of Eigenvalues, Expectation Values, and Variance Identities

### Starting Assumptions
1. $A$ is a Hermitian operator ($A^\dagger = A$, meaning $\langle\phi|A|\psi\rangle = \langle A\phi|\psi\rangle$ for all $|\phi\rangle, |\psi\rangle \in \mathbb{C}^d$) [shankar_1994, griffiths_schroeter_2018].
2. $|\psi\rangle$ is a normalized pure state ($\langle\psi|\psi\rangle = 1$).
3. Foundational Born postulate: for spectral decomposition $A = \sum_k a_k |a_k\rangle\langle a_k|$ with orthonormal eigenbasis $\{|a_k\rangle\}$, $P(a_k) = |\langle a_k|\psi\rangle|^2$ [born_1926, nielsen_chuang_2010].

### Step-by-Step Derivation
1. **Reality of eigenvalues:** For $A|a_k\rangle = a_k|a_k\rangle$ with $\langle a_k|a_k\rangle = 1$,
$$a_k = \langle a_k|A|a_k\rangle = \langle A a_k|a_k\rangle = a_k^* \langle a_k|a_k\rangle = a_k^* \implies a_k \in \mathbb{R}.$$
2. **Equivalence of statistical mean and operator expectation value:**
$$\sum_k a_k P(a_k) = \sum_k a_k \langle\psi|a_k\rangle\langle a_k|\psi\rangle = \langle\psi|\left(\sum_k a_k |a_k\rangle\langle a_k|\right)|\psi\rangle = \langle\psi|A|\psi\rangle = \langle A\rangle.$$
3. **Centered norm form of variance:** Define the Hermitian deviation operator $\tilde{A} = A - \langle A\rangle I$. Then:
$$(\Delta A)^2 \equiv \langle\psi|\tilde{A}^2|\psi\rangle = \langle\tilde{A}\psi|\tilde{A}\psi\rangle = \|(A - \langle A\rangle I)|\psi\rangle\|^2 \ge 0.$$
Expanding $\tilde{A}^2 = A^2 - 2\langle A\rangle A + \langle A\rangle^2 I$ gives the textbook algebraic identity:
$$(\Delta A)^2 = \langle\psi|A^2|\psi\rangle - 2\langle A\rangle\langle\psi|A|\psi\rangle + \langle A\rangle^2 \langle\psi|\psi\rangle = \langle A^2\rangle - \langle A\rangle^2.$$

### Physical Interpretation and Limitations
$(\Delta A)^2 = 0$ if and only if $(A - \langle A\rangle I)|\psi\rangle = \mathbf{0}$, i.e., $|\psi\rangle$ is an eigenstate of $A$. Numerically, evaluating $\|(A - \langle A\rangle I)|\psi\rangle\|^2$ avoids catastrophic cancellation near eigenstates where $\langle A^2\rangle \approx \langle A\rangle^2$.

## Derivation 2: The Robertson Uncertainty Inequality

### Starting Assumptions
1. $A$ and $B$ are finite-dimensional Hermitian operators on $\mathbb{C}^d$ [robertson_1929, griffiths_schroeter_2018].
2. $|\psi\rangle \in \mathbb{C}^d$ is normalized ($\langle\psi|\psi\rangle = 1$).
3. Cauchy–Schwarz inequality for inner products: $\|f\|^2 \|g\|^2 \ge |\langle f|g\rangle|^2$.

### Step-by-Step Derivation
Define $|f\rangle = (A - \langle A\rangle I)|\psi\rangle$ and $|g\rangle = (B - \langle B\rangle I)|\psi\rangle$, so $\|f\|^2 = (\Delta A)^2$ and $\|g\|^2 = (\Delta B)^2$. By Cauchy–Schwarz:
$$(\Delta A)^2(\Delta B)^2 = \langle f|f\rangle\langle g|g\rangle \ge |\langle f|g\rangle|^2.$$
For any complex number $z = \langle f|g\rangle$, $|z|^2 = (\mathrm{Re}\,z)^2 + (\mathrm{Im}\,z)^2 \ge (\mathrm{Im}\,z)^2 = \left(\frac{z - z^*}{2i}\right)^2$. Compute $z - z^*$:
$$\langle f|g\rangle - \langle g|f\rangle = \langle\psi|(A - \langle A\rangle I)(B - \langle B\rangle I) - (B - \langle B\rangle I)(A - \langle A\rangle I)|\psi\rangle.$$
Because scalar multiples of the identity commute with every operator, all $\langle A\rangle$ and $\langle B\rangle$ cross-terms cancel identically, leaving:
$$\langle f|g\rangle - \langle g|f\rangle = \langle\psi|(AB - BA)|\psi\rangle = \langle\psi|[A, B]|\psi\rangle.$$
Substituting into the lower bound yields:
$$(\Delta A)^2(\Delta B)^2 \ge \left(\frac{\langle\psi|[A, B]|\psi\rangle}{2i}\right)^2 = \frac{1}{4}\left|\langle\psi|[A, B]|\psi\rangle\right|^2.$$
Taking the non-negative square root yields the Robertson uncertainty relation:
$$\Delta A\,\Delta B \ge \frac{1}{2}\left|\langle\psi|[A, B]|\psi\rangle\right|.$$

### Physical Interpretation and Limitations
The bound is explicitly state-dependent through $\langle\psi|[A, B]|\psi\rangle$. For Pauli matrices $X, Y$ ($[X,Y] = 2iZ$), the bound equals $|\langle Z\rangle|$: in $|0\rangle$ it equals 1, whereas in $|+\rangle$ it drops to 0 (consistent with $\Delta X = 0$, $\Delta Y = 1$). Retaining $(\mathrm{Re}\,z)^2$ gives the tighter Schrödinger uncertainty relation [griffiths_schroeter_2018].

## Derivation 3: Repeatability of Ideal Projective Measurements

### Starting Assumptions
Postulate of projective measurement with orthogonal projectors $\{P_k\}$ ($P_k^2 = P_k$, $P_j P_k = \delta_{jk} P_k$) and outcome probability $p_k = \langle\psi|P_k|\psi\rangle > 0$ [nielsen_chuang_2010].

### Step-by-Step Derivation
Immediately after obtaining outcome $k$, the updated state is $|\psi_{\text{post}}\rangle = P_k|\psi\rangle / \sqrt{p_k}$. Repeating the same measurement yields probability for outcome $j$:
$$P(j \mid k) = \langle\psi_{\text{post}}|P_j|\psi_{\text{post}}\rangle = \frac{\langle\psi|P_k^\dagger P_j P_k|\psi\rangle}{p_k} = \frac{\delta_{jk}\langle\psi|P_k|\psi\rangle}{p_k} = \delta_{jk}.$$

### Physical Interpretation and Limitations
Outcome $k$ recurs with certainty ($P(k|k) = 1$) while all other outcomes vanish. This idealization assumes zero elapsed Hamiltonian evolution between measurements and non-destructive projection.

## Supporting References

[griffiths_schroeter_2018], [nielsen_chuang_2010], [shankar_1994], [born_1926], [heisenberg_1927], [robertson_1929].
