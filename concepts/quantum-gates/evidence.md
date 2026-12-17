# Scientific Evidence and Verification Record: Quantum Gates

- **Concept ID:** `quantum.fundamentals.quantum-gates`
- **Version:** `0.1.0` | **Schema Version:** `1.2.0`
- **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Record Date:** `2026-12-17`

## 1. Research Methodology

This package synthesizes the landmark elementary-gate universality paper by Barenco et al. (1995), core unitary-operator linear algebra from Shankar (1994), and standard quantum circuit pedagogy from Nielsen & Chuang (2010), Preskill, and Watrous (IBM Quantum Learning). Hardware instructions, pulse calibration, and cryptographic attacks are explicitly excluded.

## 2. Source Provenance and Claim-to-Source Mapping

| Scientific Claim / Mathematical Element | Citation Key | Verified Location | Epistemic Category |
| :--- | :--- | :--- | :--- |
| Universality of single-qubit $U(2)$ gates + two-qubit `CNOT` and reversible computation context | `barenco_et_al_1995` | *Phys. Rev. A* 52(5), pp. 3457–3467 | Proven mathematical theorem |
| Single-qubit Pauli, Hadamard, phase gates, controlled operations, circuit notation | `nielsen_chuang_2010` | Ch. 1 (Sec. 1.3), Ch. 2 (Sec. 2.2.2), Ch. 4 (Sec. 4.2 p. 174, Sec. 4.3 p. 177) | Established textbook synthesis |
| Classical vs. quantum circuits and discrete-time unitary evolution | `preskill_ph219` | Ch. 5 (Classical and Quantum Circuits, updated July 2015) | University lecture notes |
| Unitary matrices, $U^\dagger = U^{-1}$, Hadamard action, and circuit composition | `watrous_ibm_bqi_2025` | IBM BQI Lessons 1 & 3 (Unitary operations; Quantum circuits) | Authoritative educational material |
| Adjoints, unitary operators, and inner-product preservation | `shankar_1994` | Ch. 1 (Sec. 1.5–1.6) | Mathematical formalism |
| Impossibility of a unitary quantum cloner despite `CNOT` basis copying | `wootters_zurek_1982` | *Nature* 299(5886), pp. 802–803 | Proven mathematical theorem |

## 3. Mathematical Verification

Unitary norm preservation, all Pauli multiplication identities ($XY=iZ$, $YZ=iX$, $ZX=iY$), Hadamard conjugation identities ($H^2=I$, $HXH=Z$, $HZH=X$, $HYH=-Y$), phase identities ($S^2=Z$, $T^2=S$), non-commutative ordering ($ZX = -XZ$), and full 4-state Bell-circuit outputs (`00->Phi+`, `01->Psi+`, `10->Phi-`, `11->Psi-`) were verified analytically and numerically to `1e-12`.

## 4. Computational Verification and Independent Expected Values

- **Prototype Execution Status:** `PASS` (13/13 test cases executed against `examples.py` during pre-export verification).
- **Final Packaged File Execution Status:** `NOT RUN`.
- **Independent Expected-Value Reasoning:** All expected matrices and state vectors derive directly from exact 2×2 and 4×4 matrix algebra; invalid cases explicitly check rejection of non-unitary projectors, missing phase parameters, and 2D/4D dimension mismatches.
- **Schema Validation (Prototype):** `PASS` via `jsonschema.Draft202012Validator`.

## 5. Limitations, Idealizations, and Epistemic Boundaries

- **Idealized Model Assumptions:** Closed noiseless unitary transformations on $\mathbb{C}^2$ and $\mathbb{C}^4$ only.
- **Numerical Limitations:** IEEE 754 binary64 arithmetic with configurable `unitarity_tol = 1e-9` and test comparison tolerances `1e-12`.
- **Simulation vs. Experiment:** Matrix-vector multiplication verifies ideal linear algebra and does not specify physical hardware pulses, error rates, or experimental gate fidelity.

## 6. Governance and Disclosure

- **AI-Generated Research Disclosure:** Drafted using AI-assisted scientific research and deterministic prototype testing.
- **Pending Reviews:** Independent human scientific review and formal rights clearance remain deferred.
- **Status:** Validation level `L0`; License `NOASSERTION`.
