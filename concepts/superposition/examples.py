"""Educational computational models for Concept 02: Superposition.

Concept ID: quantum.fundamentals.superposition
Version: 0.1.0
Conventions:
- Idealized single-qubit (2D) and two-qubit (4D) pure state vectors.
- Single-qubit computational basis: |0> = [1, 0]^T, |1> = [0, 1]^T.
- Single-qubit X-basis: |+> = (|0> + |1>)/sqrt(2), |-> = (|0> - |1>)/sqrt(2).
- Complex numbers serialized as {"real": float, "imag": float}.
- Python 3 standard library only; offline, deterministic, no import side effects.
"""

from __future__ import annotations

import cmath
import math
from typing import Dict, List, Sequence, Union

ComplexDict = Dict[str, float]
ComplexLike = Union[complex, ComplexDict]
StateVectorInput = Sequence[ComplexLike]

ALLOWED_DIMENSIONS = (2, 4)
DEFAULT_NORM_TOL = 1e-9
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


def parse_state_vector(state: StateVectorInput, name: str = "state") -> List[complex]:
    if not isinstance(state, (list, tuple)):
        raise TypeError(f"{name} must be a list or tuple.")
    if len(state) not in ALLOWED_DIMENSIONS:
        raise ValueError(f"{name} must have dimension in {ALLOWED_DIMENSIONS}, got {len(state)}.")
    return [parse_complex(entry, f"{name}[{idx}]") for idx, entry in enumerate(state)]


def _norm(vec: Sequence[complex]) -> float:
    comps: List[float] = []
    for z in vec:
        comps.append(z.real)
        comps.append(z.imag)
    return math.hypot(*comps)


def linear_combination(
    c1: ComplexLike,
    state1: StateVectorInput,
    c2: ComplexLike,
    state2: StateVectorInput,
    normalize: bool = False,
) -> List[ComplexDict]:
    """Compute c1|state1> + c2|state2>, optionally normalizing the resulting ket."""
    if not isinstance(normalize, bool):
        raise TypeError("normalize must be a boolean.")
    a1 = parse_complex(c1, "c1")
    a2 = parse_complex(c2, "c2")
    v1 = parse_state_vector(state1, "state1")
    v2 = parse_state_vector(state2, "state2")
    if len(v1) != len(v2):
        raise ValueError(f"State dimensions must match: {len(v1)} != {len(v2)}.")
    combined = [a1 * x + a2 * y for x, y in zip(v1, v2)]
    if normalize:
        nrm = _norm(combined)
        if nrm == 0.0:
            raise ValueError("Linear combination is the zero vector and cannot be normalized.")
        combined = [z / nrm for z in combined]
    return [serialize_complex(z) for z in combined]


def superposition_norm_squared(
    c1: ComplexLike,
    state1: StateVectorInput,
    c2: ComplexLike,
    state2: StateVectorInput,
) -> Dict[str, float]:
    """Decompose ||c1|psi1> + c2|psi2>||^2 into direct terms and nonorthogonal interference term."""
    a1 = parse_complex(c1, "c1")
    a2 = parse_complex(c2, "c2")
    v1 = parse_state_vector(state1, "state1")
    v2 = parse_state_vector(state2, "state2")
    if len(v1) != len(v2):
        raise ValueError(f"State dimensions must match: {len(v1)} != {len(v2)}.")
    n1_sq = sum(z.real * z.real + z.imag * z.imag for z in v1)
    n2_sq = sum(z.real * z.real + z.imag * z.imag for z in v2)
    overlap = sum(x.conjugate() * y for x, y in zip(v1, v2))
    direct = (abs(a1) ** 2) * n1_sq + (abs(a2) ** 2) * n2_sq
    interference = 2.0 * (a1.conjugate() * a2 * overlap).real
    total = direct + interference
    return {
        "direct_terms": float(direct),
        "interference_term": float(interference),
        "total_norm_squared": float(max(0.0, total) if abs(total) < 1e-15 else total),
    }


def create_phase_superposition(theta: float, phi: float) -> List[ComplexDict]:
    """Construct normalized single-qubit state cos(theta/2)|0> + exp(i*phi)*sin(theta/2)|1>."""
    th = _validate_real(theta, "theta")
    ph = _validate_real(phi, "phi")
    alpha = complex(math.cos(th / 2.0), 0.0)
    beta = cmath.exp(1j * ph) * math.sin(th / 2.0)
    return [serialize_complex(alpha), serialize_complex(beta)]


def change_basis_to_x(
    state: StateVectorInput, norm_tol: float = DEFAULT_NORM_TOL
) -> List[ComplexDict]:
    """Express a normalized single-qubit Z-basis state in the X-basis {|+>, |->}."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    vec = parse_state_vector(state, "state")
    if len(vec) != 2:
        raise ValueError("change_basis_to_x requires a 2-dimensional single-qubit state.")
    nrm = _norm(vec)
    if abs(nrm * nrm - 1.0) > tol:
        raise ValueError(f"State vector is not normalized within tolerance {tol}.")
    alpha, beta = vec
    c_plus = INV_SQRT2 * (alpha + beta)
    c_minus = INV_SQRT2 * (alpha - beta)
    return [serialize_complex(c_plus), serialize_complex(c_minus)]


def compare_coherent_vs_incoherent_x(
    alpha: ComplexLike, beta: ComplexLike, norm_tol: float = DEFAULT_NORM_TOL
) -> Dict[str, float]:
    """Compare X-basis measurement probabilities for coherent superposition vs classical mixture."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    a = parse_complex(alpha, "alpha")
    b = parse_complex(beta, "beta")
    norm_sq = (a.real * a.real + a.imag * a.imag) + (b.real * b.real + b.imag * b.imag)
    if abs(norm_sq - 1.0) > tol:
        raise ValueError(f"Amplitudes must satisfy |alpha|^2 + |beta|^2 = 1 within {tol}, got {norm_sq}.")
    c_plus = INV_SQRT2 * (a + b)
    c_minus = INV_SQRT2 * (a - b)
    p_coh_plus = c_plus.real * c_plus.real + c_plus.imag * c_plus.imag
    p_coh_minus = c_minus.real * c_minus.real + c_minus.imag * c_minus.imag
    interference = (a.conjugate() * b).real
    p_class_plus = 0.5 * norm_sq
    p_class_minus = 0.5 * norm_sq
    return {
        "p_coherent_plus": float(p_coh_plus),
        "p_coherent_minus": float(p_coh_minus),
        "p_classical_plus": float(p_class_plus),
        "p_classical_minus": float(p_class_minus),
        "interference_term_plus": float(interference),
    }
