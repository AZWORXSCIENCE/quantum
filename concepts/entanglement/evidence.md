# Scientific Evidence and Verification Record: Entanglement

- **Concept ID:** `quantum.fundamentals.entanglement`
- **Version:** `0.1.0` | **Schema Version:** `1.2.0`
- **Validation Level:** `L0` | **License:** `NOASSERTION`
- **Record Date:** `2026-12-17`

## 1. Research Methodology

This package relies directly on the complete primary literature arc of quantum entanglement—from EPR (1935) and Schrödinger (1935), through Bell (1964), CHSH (1969), Cirel'son (1980), and Ghirardi–Rimini–Weber (1980), to landmark experimental violations (Freedman & Clauser 1972, Aspect et al. 1982, Hensen et al. 2015, Giustina et al. 2015) and the 2022 Royal Swedish Academy of Sciences Nobel scientific background—combined with standard quantum information references.

## 2. Source Provenance and Claim-to-Source Mapping

| Scientific Claim / Mathematical Element | Citation Key | Verified Location | Epistemic Category |
| :--- | :--- | :--- | :--- |
| EPR completeness paradox for correlated separated systems | `einstein_podolsky_rosen_1935` | *Phys. Rev.* 47(10), pp. 777–780 | Primary historical paper |
| Non-factorizability definition and coinage of entanglement | `schrodinger_1935` | *Math. Proc. Camb. Phil. Soc.* 31(4), pp. 555–563 | Primary foundational paper |
| Bell's theorem separating local hidden variables from quantum mechanics | `bell_1964` | *Physics Physique Fizika* 1(3), pp. 195–200 | Proven mathematical theorem |
| Experimentally testable CHSH inequality $|S| \le 2$ | `chsh_1969` | *Phys. Rev. Lett.* 23(15), pp. 880–884 | Proven mathematical inequality |
| Quantum maximum Tsirelson bound $|S| \le 2\sqrt{2}$ | `cirelson_1980` | *Lett. Math. Phys.* 4(2), pp. 93–100 | Proven mathematical theorem |
| General proof of no-signalling through quantum measurement | `ghirardi_rimini_weber_1980` | *Lett. Nuovo Cimento* 27(10), pp. 293–298 | Proven mathematical theorem |
| Early optical Bell tests (1972 calcium cascade; 1982 time-varying analyzers) | `freedman_clauser_1972`, `aspect_dalibard_roger_1982` | *Phys. Rev. Lett.* 28(14), pp. 938–941; 49(25), pp. 1804–1807 | Established experimental findings |
| Simultaneous loophole-free Bell violations (1.3 km NV spins & entangled photons) | `hensen_et_al_2015`, `giustina_et_al_2015` | *Nature* 526(7575), pp. 682–686; *Phys. Rev. Lett.* 115(25), 250401 | Established experimental findings |
| Synthesis of Bell violations and Nobel Physics 2022 scientific assessment | `nobel_committee_2022` | Royal Swedish Academy of Sciences Scientific Background (Oct 4, 2022) | Official institutional assessment |
| Reduced density operator, partial trace, Schmidt decomposition, CHSH game | `nielsen_chuang_2010`, `griffiths_schroeter_2018`, `preskill_ph219`, `watrous_ibm_bqi_2025` | Nielsen & Chuang Sec. 2.4.3 (p. 105), 2.5–2.6; Griffiths & Schroeter Sec. 12.2–12.3; Preskill Ch. 4; IBM BQI Lessons 2 & 4 | Established textbooks / lecture notes |

## 3. Mathematical Verification

The pure-state determinant separability criterion, partial trace for all four Bell states ($\rho_A = \rho_B = \frac{1}{2}I$, purity 0.5), partial-entanglement identity $\mathrm{Tr}(\rho_A^2) = 1 - \frac{1}{2}C^2$ (verified on $\frac{3}{5}|00\rangle + \frac{4}{5}|11\rangle \implies D = 0.48, C = 0.96, \mathrm{Tr}(\rho_A^2) = 0.5392$), no-signalling invariance under local unitaries and non-selective projective measurements at 0°, 30°, 45°, 60°, and 90°, and exact CHSH values ($2\sqrt{2}$ for $|\Phi^+\rangle$, $\sqrt{2}$ for $|00\rangle$) were verified symbolically and numerically to `1e-12`.

## 4. Computational Verification and Independent Expected Values

- **Prototype Execution Status:** `PASS` (13/13 test cases executed against `examples.py` during pre-export verification).
- **Final Packaged File Execution Status:** `NOT RUN`.
- **Independent Expected-Value Reasoning:** All expected values derive from closed-form algebra ($\det = 0.5 \implies C = 1$, $\mathrm{Tr}_B(|\Psi^-\rangle\langle\Psi^-|) = \frac{1}{2}I$, exact zero reduced-state drift under $H \otimes I$, analytical correlator $E(\theta_A, \theta_B) = \cos(\theta_A - \theta_B)$).
- **Schema Validation (Prototype):** `PASS` via `jsonschema.Draft202012Validator`.

## 5. Limitations, Idealizations, and Epistemic Boundaries

- **Idealized Model Assumptions:** Pure two-qubit states in $\mathbb{C}^4$; mixed-state separability and multipartite entanglement are outside introductory scope.
- **Numerical Limitations:** IEEE 754 binary64 arithmetic; `is_pure_reduced_state` uses `1e-8` tolerance and test assertions use `1e-12`.
- **Interpretation-Related Uncertainties:** While loophole-free Bell tests experimentally rule out local hidden-variable models that assume statistical independence ("freedom of choice"), physicists continue to evaluate competing interpretations (nonlocal hidden variables, Everettian, relational, QBism).
- **Simulation vs. Experiment:** Calling `chsh_expectation_value` computes the mathematical prediction of quantum mechanics and does **not** constitute experimental verification of nature.

## 6. Governance and Disclosure

- **AI-Generated Research Disclosure:** Drafted using AI-assisted scientific research and deterministic prototype verification.
- **Pending Reviews:** Independent human scientific review and formal rights clearance remain deferred.
- **Status:** Validation level `L0`; License `NOASSERTION`.
