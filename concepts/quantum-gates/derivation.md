# Derivations: Quantum Gates

- **Concept ID:** `quantum.fundamentals.quantum-gates` | **Version:** `0.1.0`
- **Conventions:** $\mathcal{H} = \mathbb{C}^2$ or $\mathbb{C}^4$; big-endian basis $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$; chronological gate sequence $[U_1, U_2]$ corresponds to matrix product $U_2 U_1$.

## Derivation 1: Preservation of Inner Products and State Normalization Under Unitary Operators

### Starting Assumptions
Let $U$ be a linear operator on $\mathbb{C}^d$ satisfying $U^\dagger U = I$, where $(U^\dagger)_{jk} = U_{kj}^*$ defines the adjoint via $\langle U^\dagger\phi|\psi\rangle = \langle\phi|U|\psi\rangle$ [shankar_1994, nielsen_chuang_2010].

### Step-by-Step Derivation
For any two vectors $|\phi\rangle, |\psi\rangle \in \mathbb{C}^d$, compute the inner product of their images $|\phi'\rangle = U|\phi\rangle$ and $|\psi'\rangle = U|\psi\rangle$:
$$\langle\phi'|\psi'\rangle = (U|\phi\rangle)^\dagger (U|\psi\rangle) = \langle\phi|U^\dagger U|\psi\rangle = \langle\phi|I|\psi\rangle = \langle\phi|\psi\rangle.$$
Setting $|\phi\rangle = |\psi\rangle$ gives:
$$\|U|\psi\rangle\|^2 = \langle\psi|\psi\rangle = \||\psi\rangle\|^2.$$
Conversely, if a matrix $U$ preserves norms for every vector in $\mathbb{C}^d$, the polarization identity implies it preserves all inner products, forcing $U^\dagger U = I$ (and in finite dimensions, $U U^\dagger = I$ automatically) [watrous_ibm_bqi_2025].

### Physical Interpretation and Limitations
Unitarity is the exact necessary and sufficient linear condition guaranteeing that total Born probability remains 1 for every possible input state. Non-unitary processes (measurements, noise, dissipation) require open-system Kraus operators or projection postulates instead.

## Derivation 2: Elementary Single-Qubit Gate Identities ($H^2 = I$, $HZH = X$, $XY = iZ$)

### Starting Assumptions
Explicit matrix definitions of $H, X, Y, Z$ in the computational basis $\{|0\rangle, |1\rangle\}$ [nielsen_chuang_2010].

### Step-by-Step Derivation
1. **Self-inverse property of Hadamard:**
$$H^2 = \frac{1}{2}\begin{pmatrix}1 & 1\\ 1 & -1\end{pmatrix}\begin{pmatrix}1 & 1\\ 1 & -1\end{pmatrix} = \frac{1}{2}\begin{pmatrix}1+1 & 1-1\\ 1-1 & 1+1\end{pmatrix} = \begin{pmatrix}1 & 0\\ 0 & 1\end{pmatrix} = I.$$
Since $H^\dagger = H$, $H$ is both Hermitian and unitary.
2. **Basis-conjugation identity $HZH = X$:**
$$HZ = \frac{1}{\sqrt{2}}\begin{pmatrix}1 & 1\\ 1 & -1\end{pmatrix}\begin{pmatrix}1 & 0\\ 0 & -1\end{pmatrix} = \frac{1}{\sqrt{2}}\begin{pmatrix}1 & -1\\ 1 & 1\end{pmatrix},$$
$$HZH = \frac{1}{2}\begin{pmatrix}1 & -1\\ 1 & 1\end{pmatrix}\begin{pmatrix}1 & 1\\ 1 & -1\end{pmatrix} = \frac{1}{2}\begin{pmatrix}0 & 2\\ 2 & 0\end{pmatrix} = \begin{pmatrix}0 & 1\\ 1 & 0\end{pmatrix} = X.$$
3. **Pauli product $XY = iZ$:**
$$XY = \begin{pmatrix}0 & 1\\ 1 & 0\end{pmatrix}\begin{pmatrix}0 & -i\\ i & 0\end{pmatrix} = \begin{pmatrix}i & 0\\ 0 & -i\end{pmatrix} = i\begin{pmatrix}1 & 0\\ 0 & -1\end{pmatrix} = iZ.$$

### Physical Interpretation and Limitations
$HZH = X$ shows that a phase flip in the $X$-basis acts as a bit flip in the $Z$-basis (and vice versa). Because $XY = iZ$ and $YX = -iZ$, Pauli gates anti-commute ($XY + YX = 0$), confirming that circuit ordering critically alters relative phases.

## Derivation 3: Unitary Circuit Matrix for Two-Qubit Bell-State Generation

### Starting Assumptions
Big-endian ordering $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$, parallel operator $H \otimes I$, and $\mathrm{CNOT}_{A\to B}$ [nielsen_chuang_2010, barenco_et_al_1995].

### Step-by-Step Derivation
Compute the 4×4 Kronecker product $H \otimes I$:
$$H \otimes I = \frac{1}{\sqrt{2}}\begin{pmatrix}1\cdot I & 1\cdot I\\ 1\cdot I & -1\cdot I\end{pmatrix} = \frac{1}{\sqrt{2}}\begin{pmatrix}1 & 0 & 1 & 0\\ 0 & 1 & 0 & 1\\ 1 & 0 & -1 & 0\\ 0 & 1 & 0 & -1\end{pmatrix}.$$
Compose chronologically ($H\otimes I$ first, then $\mathrm{CNOT}_{A\to B}$), which swaps rows 3 and 4 (0-indexed rows 2 and 3):
$$U_{\text{Bell}} = \mathrm{CNOT}_{A\to B}(H \otimes I) = \frac{1}{\sqrt{2}}\begin{pmatrix}1 & 0 & 1 & 0\\ 0 & 1 & 0 & 1\\ 0 & 1 & 0 & -1\\ 1 & 0 & -1 & 0\end{pmatrix}.$$
Its four columns are precisely the four orthonormal Bell states $|\Phi^+\rangle, |\Psi^+\rangle, |\Phi^-\rangle, |\Psi^-\rangle$ corresponding to inputs $|00\rangle, |01\rangle, |10\rangle, |11\rangle$.

### Physical Interpretation and Limitations
Because $U_{\text{Bell}}$ is a product of unitary matrices, it is unitary and maps the orthonormal computational basis bijectively onto the orthonormal Bell basis.

## Supporting References

[nielsen_chuang_2010], [barenco_et_al_1995], [shankar_1994], [watrous_ibm_bqi_2025], [preskill_ph219].
