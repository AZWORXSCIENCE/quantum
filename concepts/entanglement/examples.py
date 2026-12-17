"""Educational computational models for Concept 06: Entanglement.

Concept ID: quantum.fundamentals.entanglement
Version: 0.1.0
Conventions:
- Idealized pure two-qubit state vectors in C^4 under big-endian basis ordering:
  |00>, |01>, |10>, |11> (qubit A = left bit, qubit B = right bit).
- Canonical Bell states:
  |Phi+> = (|00> + |11>)/sqrt(2), |Phi-> = (|00> - |11>)/sqrt(2),
  |Psi+> = (|01> + |10>)/sqrt(2), |Psi-> = (|01> - |10>)/sqrt(2).
- Pure-state separability criterion: c_00*c_11 - c_01*c_10 == 0 (concurrence C = 2|det|).
- Numerical computations of CHSH expectations represent theoretical quantum predictions
  for idealized models, not experimental evidence.
- Complex numbers serialized as {"real": float, "imag": float}.
- Python 3 standard library only; offline, deterministic, no import side effects.
"""

from __future__ import annotations

import math
from typing import Dict, List, Sequence, Union

ComplexDict = Dict[str, float]
ComplexLike = Union[complex, ComplexDict]
StateVectorInput = Sequence[ComplexLike]
MatrixInput = Sequence[Sequence[ComplexLike]]

DEFAULT_TOL = 1e-9
INV_SQRT2 = 1.0 / math.sqrt(2.0)


def _validate_real(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def parse_complex(value: ComplexLike, name: str = "amplitude") -> complex:
    if isinstance(value, complex):
        return complex(_validate_real(value.real, f"{name}.real"), _validate_real(value.imag, f"{name}.imag"))
    if isinstance(value, dict):
        if set(value.keys()) != {"real", "imag"}:
            raise ValueError(f"{name} dict must have exactly keys 'real' and 'imag'.")
        return complex(_validate_real(value["real"], f"{name}.real"), _validate_real(value["imag"], f"{name}.imag"))
    raise TypeError(f"{name} must be complex or {{'real': float, 'imag': float}}.")


def serialize_complex(z: complex) -> ComplexDict:
    return {
        "real": 0.0 if abs(z.real) == 0.0 else float(z.real),
        "imag": 0.0 if abs(z.imag) == 0.0 else float(z.imag),
    }


def _parse_two_qubit_state(state_ab: StateVectorInput, tol: float, name: str = "state_ab") -> List[complex]:
    if not isinstance(state_ab, (list, tuple)) or len(state_ab) != 4:
        raise ValueError(f"{name} must be a 4-dimensional two-qubit state vector.")
    vec = [parse_complex(entry, f"{name}[{i}]") for i, entry in enumerate(state_ab)]
    nsq = sum(z.real * z.real + z.imag * z.imag for z in vec)
    if abs(nsq - 1.0) > tol:
        raise ValueError(f"{name} is not normalized within tolerance {tol}: norm^2 = {nsq}.")
    return vec


def _parse_unitary_2x2(matrix: MatrixInput, tol: float, name: str = "unitary_a") -> List[List[complex]]:
    if not isinstance(matrix, (list, tuple)) or len(matrix) != 2:
        raise ValueError(f"{name} must be a 2x2 unitary matrix.")
    mat: List[List[complex]] = []
    for r_idx, row in enumerate(matrix):
        if not isinstance(row, (list, tuple)) or len(row) != 2:
            raise ValueError(f"{name} row {r_idx} must have length 2.")
        mat.append([parse_complex(x, f"{name}[{r_idx}][{c_idx}]") for c_idx, x in enumerate(row)])
    for i in range(2):
        for j in range(2):
            prod = sum(mat[k][i].conjugate() * mat[k][j] for k in range(2))
            target = 1.0 if i == j else 0.0
            if abs(prod - target) > tol:
                raise ValueError(f"{name} is not unitary within tolerance {tol}.")
    return mat


def bell_state(label: str) -> List[ComplexDict]:
    """Return canonical normalized Bell state vector for 'Phi+', 'Phi-', 'Psi+', or 'Psi-'."""
    if not isinstance(label, str):
        raise TypeError("label must be a string.")
    states = {
        "Phi+": [INV_SQRT2 + 0j, 0j, 0j, INV_SQRT2 + 0j],
        "Phi-": [INV_SQRT2 + 0j, 0j, 0j, -INV_SQRT2 + 0j],
        "Psi+": [0j, INV_SQRT2 + 0j, INV_SQRT2 + 0j, 0j],
        "Psi-": [0j, INV_SQRT2 + 0j, -INV_SQRT2 + 0j, 0j],
    }
    if label not in states:
        raise ValueError(f"Unknown Bell state label '{label}'. Choose from {sorted(states.keys())}.")
    return [serialize_complex(z) for z in states[label]]


def joint_probabilities(state_ab: StateVectorInput, norm_tol: float = DEFAULT_TOL) -> Dict[str, float]:
    """Compute joint computational-basis probabilities P(00), P(01), P(10), P(11)."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    vec = _parse_two_qubit_state(state_ab, tol)
    labels = ("00", "01", "10", "11")
    return {lbl: float(abs(z) ** 2) for lbl, z in zip(labels, vec)}


def marginal_probabilities(
    state_ab: StateVectorInput, norm_tol: float = DEFAULT_TOL
) -> Dict[str, Dict[str, float]]:
    """Compute single-qubit marginal Z-basis distributions for qubit A and qubit B."""
    jp = joint_probabilities(state_ab, norm_tol)
    return {
        "qubit_a": {"0": float(jp["00"] + jp["01"]), "1": float(jp["10"] + jp["11"])},
        "qubit_b": {"0": float(jp["00"] + jp["10"]), "1": float(jp["01"] + jp["11"])},
    }


def check_pure_separability(
    state_ab: StateVectorInput, norm_tol: float = DEFAULT_TOL, tol: float = DEFAULT_TOL
) -> Dict[str, Union[float, bool, ComplexDict]]:
    """Test whether a pure two-qubit state is separable via det = c_00*c_11 - c_01*c_10."""
    ntol = _validate_real(norm_tol, "norm_tol")
    stol = _validate_real(tol, "tol")
    if ntol < 0.0 or stol < 0.0:
        raise ValueError("Tolerances must be non-negative.")
    c00, c01, c10, c11 = _parse_two_qubit_state(state_ab, ntol)
    det = c00 * c11 - c01 * c10
    concurrence = 2.0 * abs(det)
    return {
        "determinant": serialize_complex(det),
        "concurrence": float(concurrence),
        "is_separable": bool(concurrence <= stol),
        "is_entangled": bool(concurrence > stol),
    }


def reduced_density_matrix(
    state_ab: StateVectorInput, subsystem: str = "A", norm_tol: float = DEFAULT_TOL
) -> Dict[str, object]:
    """Compute 2x2 reduced density matrix rho_A = Tr_B(|psi><psi|) or rho_B = Tr_A(|psi><psi|) and purity."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    if not isinstance(subsystem, str) or subsystem.upper() not in ("A", "B"):
        raise ValueError("subsystem must be 'A' or 'B'.")
    c00, c01, c10, c11 = _parse_two_qubit_state(state_ab, tol)
    if subsystem.upper() == "A":
        r00 = complex(abs(c00) ** 2 + abs(c01) ** 2, 0.0)
        r01 = c00 * c10.conjugate() + c01 * c11.conjugate()
        r10 = r01.conjugate()
        r11 = complex(abs(c10) ** 2 + abs(c11) ** 2, 0.0)
    else:
        r00 = complex(abs(c00) ** 2 + abs(c10) ** 2, 0.0)
        r01 = c00 * c01.conjugate() + c10 * c11.conjugate()
        r10 = r01.conjugate()
        r11 = complex(abs(c01) ** 2 + abs(c11) ** 2, 0.0)
    rho = [[r00, r01], [r10, r11]]
    trace_val = (r00 + r11).real
    purity = (r00 * r00 + r01 * r10 + r10 * r01 + r11 * r11).real
    return {
        "subsystem": subsystem.upper(),
        "matrix": [[serialize_complex(z) for z in row] for row in rho],
        "trace": float(trace_val),
        "purity": float(purity),
        "is_pure_reduced_state": bool(abs(purity - 1.0) <= 1e-8),
    }


def verify_no_signalling_local_unitary(
    state_ab: StateVectorInput,
    unitary_a: MatrixInput,
    norm_tol: float = DEFAULT_TOL,
    tol: float = DEFAULT_TOL,
) -> Dict[str, object]:
    """Verify that applying any local unitary U_A (x) I leaves qubit B's reduced state and marginals invariant."""
    ntol = _validate_real(norm_tol, "norm_tol")
    ctol = _validate_real(tol, "tol")
    if ntol < 0.0 or ctol < 0.0:
        raise ValueError("Tolerances must be non-negative.")
    vec = _parse_two_qubit_state(state_ab, ntol)
    u = _parse_unitary_2x2(unitary_a, ntol)
    c00, c01, c10, c11 = vec
    new_vec = [
        u[0][0] * c00 + u[0][1] * c10,
        u[0][0] * c01 + u[0][1] * c11,
        u[1][0] * c00 + u[1][1] * c10,
        u[1][0] * c01 + u[1][1] * c11,
    ]
    before_rho_b = reduced_density_matrix(vec, "B", ntol)["matrix"]
    after_rho_b = reduced_density_matrix(new_vec, "B", ntol)["matrix"]
    before_marg_b = marginal_probabilities(vec, ntol)["qubit_b"]
    after_marg_b = marginal_probabilities(new_vec, ntol)["qubit_b"]
    max_rho_diff = 0.0
    for i in range(2):
        for j in range(2):
            zb = parse_complex(before_rho_b[i][j])
            za = parse_complex(after_rho_b[i][j])
            max_rho_diff = max(max_rho_diff, abs(zb - za))
    return {
        "marginal_b_before": before_marg_b,
        "marginal_b_after": after_marg_b,
        "max_reduced_state_diff": float(max_rho_diff),
        "no_signalling_preserved": bool(max_rho_diff <= ctol),
    }


def chsh_expectation_value(
    state_ab: StateVectorInput,
    angle_a0: float,
    angle_a1: float,
    angle_b0: float,
    angle_b1: float,
    norm_tol: float = DEFAULT_TOL,
) -> Dict[str, Union[float, bool]]:
    """Compute theoretical quantum CHSH parameter S = E(a0,b0) + E(a0,b1) + E(a1,b0) - E(a1,b1)."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    a0 = _validate_real(angle_a0, "angle_a0")
    a1 = _validate_real(angle_a1, "angle_a1")
    b0 = _validate_real(angle_b0, "angle_b0")
    b1 = _validate_real(angle_b1, "angle_b1")
    vec = _parse_two_qubit_state(state_ab, tol)

    def _op_xz(theta: float) -> List[List[complex]]:
        ct, st = math.cos(theta), math.sin(theta)
        return [[complex(ct, 0.0), complex(st, 0.0)], [complex(st, 0.0), complex(-ct, 0.0)]]

    def _correlator(th_a: float, th_b: float) -> float:
        oa = _op_xz(th_a)
        ob = _op_xz(th_b)
        out = [0j] * 4
        for i in range(2):
            for k in range(2):
                row_idx = 2 * i + k
                acc = 0j
                for j in range(2):
                    for l in range(2):
                        acc += oa[i][j] * ob[k][l] * vec[2 * j + l]
                out[row_idx] = acc
        exp_val = sum(v.conjugate() * o for v, o in zip(vec, out))
        return float(exp_val.real)

    e00 = _correlator(a0, b0)
    e01 = _correlator(a0, b1)
    e10 = _correlator(a1, b0)
    e11 = _correlator(a1, b1)
    s_val = e00 + e01 + e10 - e11
    return {
        "E_a0_b0": e00,
        "E_a0_b1": e01,
        "E_a1_b0": e10,
        "E_a1_b1": e11,
        "S_value": float(s_val),
        "exceeds_classical_bound": bool(abs(s_val) > 2.0 + 1e-12),
    }
