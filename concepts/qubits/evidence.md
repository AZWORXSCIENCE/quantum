# Scientific Evidence and Verification Record: Qubits

- **Concept ID:** `quantum.fundamentals.qubits`
- **Version:** `0.1.0` | **Schema Version:** `1.2.0`
- **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Record Date:** `2026-12-17`

## 1. Research Methodology

This package integrates primary quantum information papers (Schumacher 1995, Holevo 1973, Wootters & Zurek 1982), Felix Bloch's 1946 nuclear induction paper, and authoritative textbooks and university lecture notes. All conventions (Bloch parameterization, big-endian two-qubit ordering, pole degeneracy) are stated explicitly.

## 2. Source Provenance and Claim-to-Source Mapping

| Scientific Claim / Mathematical Element | Citation Key | Verified Location | Epistemic Category |
| :--- | :--- | :--- | :--- |
| Coinage and information-theoretic definition of the "qubit" | `schumacher_1995` | *Phys. Rev. A* 51(4), pp. 2738–2747 | Primary scientific paper |
| Nuclear spin vector dynamics underlying Bloch sphere geometry | `bloch_1946` | *Phys. Rev.* 70(7–8), pp. 460–474 | Primary scientific paper |
| Single-qubit Bloch sphere, multiple qubits, Pauli operators | `nielsen_chuang_2010` | Ch. 1 (Sec. 1.2, 1.2.1, pp. 13–17), Ch. 2 (Sec. 2.1, 2.2) | Established textbook synthesis |
| Accessible classical information upper bound (1 bit/qubit) | `holevo_1973`, `nielsen_chuang_2010` | *Probl. Inf. Transm.* 9(3), pp. 177–183; Sec. 12.1.1 (p. 531) | Proven mathematical theorem |
| Impossibility of cloning arbitrary unknown pure quantum states | `wootters_zurek_1982`, `watrous_ibm_bqi_2025` | *Nature* 299(5886), pp. 802–803; IBM BQI Lesson 3 | Proven mathematical theorem |
| Bloch ball mixed states, open-system qubits, and tensor products | `preskill_ph219`, `watrous_ibm_bqi_2025`, `griffiths_schroeter_2018` | Preskill Ch. 2; IBM BQI Lessons 1–2; Griffiths & Schroeter Sec. 4.4.1 | Established educational / textbook synthesis |

## 3. Mathematical Verification

Canonical Bloch angle reduction, the exact algebraic identity $r_x^2 + r_y^2 + r_z^2 = (|\alpha|^2+|\beta|^2)^2 = 1$, Pauli expectation equivalence, and worked values for $(\theta,\phi) = (\pi/3, \pi/2)$ ($r = (0, \sqrt{3}/2, 0.5)$, $P(+i) = \frac{1+\sqrt{3}/2}{2} \approx 0.9330127$) were verified symbolically and numerically to `1e-12`.

## 4. Computational Verification and Independent Expected Values

- **Prototype Execution Status:** `PASS` (13/13 test cases executed against `examples.py` during pre-export verification).
- **Final Packaged File Execution Status:** `NOT RUN`.
- **Independent Expected-Value Reasoning:** Expected outputs follow from exact trigonometric values ($\cos(\pi/6) = \sqrt{3}/2$, $\sin(\pi/6) = 1/2$), cardinal Bloch poles, global phase invariance of $i|+i\rangle$, and direct Kronecker multiplication of $|0\rangle \otimes |-\rangle$.
- **Schema Validation (Prototype):** `PASS` via `jsonschema.Draft202012Validator`.

## 5. Limitations, Idealizations, and Epistemic Boundaries

- **Idealized Model Assumptions:** Pure single-qubit ($\|\vec{r}\| = 1$) and two-qubit states in $\mathbb{C}^2$ and $\mathbb{C}^4$; noisy channels ($T_1$, $T_2$) are described conceptually only.
- **Numerical Limitations:** `bloch_angles_from_state` clamps $r_z \in [-1, 1]$ before `math.acos` and treats $\sqrt{r_x^2+r_y^2} \le 10^{-12}$ as a degenerate pole returning $\phi = 0.0$.
- **Interpretation-Related Uncertainties:** Ontological status of the qubit state vector remains interpretation-dependent; geometric Bloch predictions for measurement statistics are interpretation-neutral.
- **Simulation vs. Experiment:** Python calculations verify idealized $\mathbb{C}^2$/$\mathbb{C}^4$ arithmetic and do not model physical qubit fabrication or experimental noise.

## 6. Governance and Disclosure

- **AI-Generated Research Disclosure:** Drafted using AI-assisted research and deterministic prototype testing.
- **Pending Reviews:** Independent human scientific review and formal rights clearance remain deferred.
- **Status:** Validation level `L0`; License `NOASSERTION`.
