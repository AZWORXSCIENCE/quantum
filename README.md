![AZWORX SCIENCE — quantum repository header](https://raw.githubusercontent.com/AZWORXSCIENCE/.github/8484d5889581d0a60b0e62708364656e65051f30/branding/repositories/quantum/header.svg)

# quantum
Fisika dan komputasi kuantum

**Draft-active · Applied & Advanced Sciences** — Quantum theory and educational computing. Core [1.2.0](https://github.com/AZWORXSCIENCE/core/tree/538f9dc36969837593076d0c4921b22f181a10e8) pinned. Founder provided Gemini research; ChatGPT performed engineering integration. All content is an educational draft, L0 / NOASSERTION. No scientific certification, release, blanket license grant or hazardous real-world procedures. Human scientific and rights reviews remain pending.

## Mission 08 — six concept packages

- [quantum states](concepts/quantum-states/theory.md) · `quantum.fundamentals.quantum-states` · [Bahasa Indonesia](concepts/quantum-states/learn.id.md)
- [superposition](concepts/superposition/theory.md) · `quantum.fundamentals.superposition` · [Bahasa Indonesia](concepts/superposition/learn.id.md)
- [measurement](concepts/measurement/theory.md) · `quantum.fundamentals.measurement` · [Bahasa Indonesia](concepts/measurement/learn.id.md)
- [qubits](concepts/qubits/theory.md) · `quantum.fundamentals.qubits` · [Bahasa Indonesia](concepts/qubits/learn.id.md)
- [quantum gates](concepts/quantum-gates/theory.md) · `quantum.fundamentals.quantum-gates` · [Bahasa Indonesia](concepts/quantum-gates/learn.id.md)
- [entanglement](concepts/entanglement/theory.md) · `quantum.fundamentals.entanglement` · [Bahasa Indonesia](concepts/entanglement/learn.id.md)

## Reproduce engineering checks

With Core checked out at the pinned revision:

```sh
python path/to/core/validator.py concepts/*/concept.json
python -I -B tests/run_cases.py .
```

[Mission plan](MISSION_08_PLAN.md) · [Research summary](RESEARCH_SUMMARY.md) · [Integration evidence](evidence/mission-08-integration.json) · [Source registry](SOURCE_REGISTRY.json) · [Contributing](CONTRIBUTING.md) · [Agent instructions](AGENTS.md).

[Organization registry](https://github.com/AZWORXSCIENCE/science/blob/main/registry/repositories.json) · [Governance V2.1](https://github.com/AZWORXSCIENCE/science/blob/main/decisions/0002-governance-v2.1.md) · [Multi-license policy](https://github.com/AZWORXSCIENCE/science/blob/main/LICENSING.md). Existing Atlas branding preserved.
