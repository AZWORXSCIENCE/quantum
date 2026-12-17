# Scientific Evidence and Verification Record: Quantum States

- **Concept ID:** `quantum.fundamentals.quantum-states`
- **Version:** `0.1.0` | **Schema Version:** `1.2.0`
- **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Record Date:** `2026-12-17`

## 1. Research Methodology

This package synthesizes peer-reviewed foundational papers, standard university textbooks in quantum mechanics and quantum information, and open university/institutional lecture courses. All publication metadata (authors, years, journals/publishers, DOIs/URLs, and chapter/section locations) were verified against authoritative publisher records and academic repositories prior to citation. Original explanations and Python implementations were authored specifically for AZWORXSCIENCE without copying copyrighted text or code.

## 2. Source Provenance and Claim-to-Source Mapping

| Scientific Claim / Mathematical Element | Citation Key | Verified Location | Epistemic Category |
| :--- | :--- | :--- | :--- |
| Discrete two-level deflection of neutral silver atoms in inhomogeneous magnetic field | `gerlach_stern_1922` | *Z. Phys.* 9(1), pp. 349–352 | Established experimental finding |
| Statistical interpretation of complex amplitudes as probability amplitudes | `born_1926` | *Z. Phys.* 37(12), pp. 863–867 | Foundational postulate |
| Bra-ket notation for vectors and dual vectors | `dirac_1939` | *Math. Proc. Camb. Phil. Soc.* 35(3), pp. 416–418 | Mathematical formalism |
| Hilbert spaces, inner products, Dirac notation, spin-1/2, atomic orbitals, pure vs. mixed states | `griffiths_schroeter_2018` | Ch. 3 (Sec. 3.1, 3.6.2), Ch. 4 (Sec. 4.2, 4.4.1), Ch. 12 (Sec. 12.3) | Established textbook synthesis |
| Linear vector spaces, dual spaces, adjoints, postulates of QM | `shankar_1994` | Ch. 1 (Sec. 1.1–1.3), Ch. 4 (Sec. 4.1–4.2) | Mathematical formalism / postulates |
| State-space postulate, global vs. relative phase, computational basis, density operators | `nielsen_chuang_2010` | Ch. 1 (Sec. 1.2), Ch. 2 (Sec. 2.1, 2.2.1, 2.4) | Established textbook synthesis |
| Pure states as rays, ensembles, and open-system mixed states | `preskill_ph219` | Ch. 2 (Foundations I: States and Ensembles, updated July 2015) | University lecture notes |
| Essential role of complex numbers and distinction from classical probabilities | `mit_ocw_804_2016`, `watrous_ibm_bqi_2025` | MIT 8.04 Part 1 Note 1; IBM BQI Lesson 1 (Single systems: Quantum information) | Authoritative educational material |

## 3. Mathematical Verification

All algebraic identities in `derivation.md` (normalization scaling, conjugate symmetry, positive definiteness, global-phase invariance, relative-phase interference term, and pure-versus-mixed state purity $\mathrm{Tr}(\rho_+^2)=1$ vs. $\mathrm{Tr}(\rho_{\text{mix}}^2)=0.5$) were verified both analytically and numerically to `1e-12` precision.

## 4. Computational Verification and Independent Expected Values

- **Prototype Execution Status:** `PASS` (14/14 test cases executed against `examples.py` during pre-export verification).
- **Final Packaged File Execution Status:** `NOT RUN` (awaiting extraction and test execution in target CI pipeline).
- **Independent Expected-Value Reasoning:** All expected values in `test_cases.json` were computed analytically from exact arithmetic (e.g., Pythagorean triple $(3, 4i) \to (3/5, 4i/5)$ giving probabilities $9/25=0.36$ and $16/25=0.64$; exact cancellation $-i+i=0$ for `QS_N03`; exact $\langle +i|+\rangle = (1-i)/2$ for `QS_N05`; exact underflow resilience test `QS_S01` with `1e-200` amplitudes).
- **Schema Validation (Prototype):** `PASS` against verbatim `concept.schema.v1.2.0.json` via `jsonschema.Draft202012Validator`.

## 5. Limitations, Idealizations, and Epistemic Boundaries

- **Idealized Model Assumptions:** Closed, noise-free, finite-dimensional pure states in $\mathbb{C}^2$ or $\mathbb{C}^4$.
- **Numerical Limitations:** IEEE 754 binary64 precision (`~1e-16` relative rounding); `math.hypot` mitigates overflow/underflow during normalization, but inner products of amplitudes below `1e-160` can still underflow to `0.0`.
- **Interpretation-Related Uncertainties:** Foundational debates over whether the quantum state vector is ontic or epistemic remain open; this package limits claims strictly to empirically verified mathematical formalism.
- **Simulation vs. Experiment:** Deterministic Python state-vector operations illustrate Hilbert-space linear algebra and do not constitute physical measurements or new experimental evidence.

## 6. Governance and Disclosure

- **AI-Generated Research Disclosure:** Drafted using AI-assisted deep scientific research and programmatic prototype verification.
- **Pending Reviews:** Independent human scientific peer review and formal third-party rights/licensing clearance remain deferred.
- **Status:** Validation level `L0`; License `NOASSERTION`.
