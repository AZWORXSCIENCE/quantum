"""Educational computational models for Concept 01: Quantum States.

Concept ID: quantum.fundamentals.quantum-states
Version: 0.1.0
Conventions:
- Idealized finite-dimensional state vectors of dimension 2 (single qubit /
  two-level system) or 4 (two qubits / composite two-level system).
- Computational basis ordering:
  - 2D: |0> = [1, 0]^T, |1> = [0, 1]^T
  - 4D: |00>, |01>, |10>, |11>
- Complex numbers are serialized in JSON as {"real": float, "imag": float}.
- Inner product follows the physics convention:
  <phi|psi> = sum_k conj(phi_k) * psi_k (conjugate-linear in bra, linear in ket).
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


def _validate_real_number(value: object, name: str) -> float:
    """Validate that a value is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def parse_complex(value: ComplexLike, name: str = "amplitude") -> complex:
    """Parse a JSON complex object {'real': r, 'imag': i} or Python complex."""
    if isinstance(value, complex):
        real = _validate_real_number(value.real, f"{name}.real")
        imag = _validate_real_number(value.imag, f"{name}.imag")
        return complex(real, imag)
    if isinstance(value, dict):
        if set(value.keys()) != {"real", "imag"}:
            raise ValueError(
                f"{name} dict must have exactly keys 'real' and 'imag', got {sorted(value.keys())}."
            )
        real = _validate_real_number(value["real"], f"{name}.real")
        imag = _validate_real_number(value["imag"], f"{name}.imag")
        return complex(real, imag)
    raise TypeError(
        f"{name} must be a complex number or dict {{'real': float, 'imag': float}}, "
        f"got {type(value).__name__}."
    )


def serialize_complex(z: complex) -> ComplexDict:
    """Serialize a Python complex number to {'real': float, 'imag': float}."""
    real = 0.0 if abs(z.real) == 0.0 else float(z.real)
    imag = 0.0 if abs(z.imag) == 0.0 else float(z.imag)
    return {"real": real, "imag": imag}


def parse_state_vector(state: StateVectorInput, name: str = "state") -> List[complex]:
    """Validate and parse a 2D or 4D quantum state vector."""
    if not isinstance(state, (list, tuple)):
        raise TypeError(f"{name} must be a list or tuple of complex amplitudes.")
    if len(state) not in ALLOWED_DIMENSIONS:
        raise ValueError(
            f"{name} must have dimension in {ALLOWED_DIMENSIONS}, got {len(state)}."
        )
    return [parse_complex(entry, f"{name}[{idx}]") for idx, entry in enumerate(state)]


def state_norm(state: StateVectorInput) -> float:
    """Compute the Euclidean norm ||psi|| = sqrt(<psi|psi>) using overflow-safe hypot."""
    vec = parse_state_vector(state, "state")
    components: List[float] = []
    for z in vec:
        components.append(z.real)
        components.append(z.imag)
    return math.hypot(*components)


def is_normalized(state: StateVectorInput, tol: float = DEFAULT_NORM_TOL) -> bool:
    """Return True if |<psi|psi> - 1| <= tol."""
    tol_val = _validate_real_number(tol, "tol")
    if tol_val < 0.0:
        raise ValueError("tol must be non-negative.")
    norm = state_norm(state)
    return abs(norm * norm - 1.0) <= tol_val


def normalize_state(state: StateVectorInput) -> List[ComplexDict]:
    """Return the normalized state vector |psi>/||psi|| in JSON complex format."""
    vec = parse_state_vector(state, "state")
    norm = state_norm(vec)
    if norm == 0.0:
        raise ValueError("Zero vector cannot be normalized into a physical quantum state.")
    return [serialize_complex(z / norm) for z in vec]


def inner_product(bra_state: StateVectorInput, ket_state: StateVectorInput) -> ComplexDict:
    """Compute the Dirac inner product <phi|psi> = sum_k conj(phi_k) * psi_k."""
    bra_vec = parse_state_vector(bra_state, "bra_state")
    ket_vec = parse_state_vector(ket_state, "ket_state")
    if len(bra_vec) != len(ket_vec):
        raise ValueError(
            f"State dimensions must match for inner product: {len(bra_vec)} != {len(ket_vec)}."
        )
    total = sum(b.conjugate() * k for b, k in zip(bra_vec, ket_vec))
    return serialize_complex(total)


def are_orthogonal(
    state_a: StateVectorInput, state_b: StateVectorInput, tol: float = DEFAULT_NORM_TOL
) -> bool:
    """Return True if two non-zero states satisfy |<a|b>| <= tol."""
    tol_val = _validate_real_number(tol, "tol")
    if tol_val < 0.0:
        raise ValueError("tol must be non-negative.")
    vec_a = parse_state_vector(state_a, "state_a")
    vec_b = parse_state_vector(state_b, "state_b")
    if len(vec_a) != len(vec_b):
        raise ValueError("State dimensions must match.")
    if state_norm(vec_a) == 0.0 or state_norm(vec_b) == 0.0:
        raise ValueError("Orthogonality check requires non-zero state vectors.")
    ip = sum(a.conjugate() * b for a, b in zip(vec_a, vec_b))
    return abs(ip) <= tol_val


def apply_global_phase(state: StateVectorInput, phase_rad: float) -> List[ComplexDict]:
    """Multiply a state vector by a global phase factor exp(i * phase_rad)."""
    vec = parse_state_vector(state, "state")
    phi = _validate_real_number(phase_rad, "phase_rad")
    factor = cmath.exp(1j * phi)
    return [serialize_complex(factor * z) for z in vec]


def basis_probabilities(state: StateVectorInput, norm_tol: float = DEFAULT_NORM_TOL) -> List[float]:
    """Compute computational basis probabilities |c_k|^2 for a normalized state."""
    tol_val = _validate_real_number(norm_tol, "norm_tol")
    if tol_val < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    vec = parse_state_vector(state, "state")
    probs = [z.real * z.real + z.imag * z.imag for z in vec]
    if abs(sum(probs) - 1.0) > tol_val:
        raise ValueError(
            f"State vector is not normalized within tolerance {tol_val}: norm^2 = {sum(probs)}."
        )
    return probs


def equivalent_up_to_global_phase(
    state_a: StateVectorInput, state_b: StateVectorInput, tol: float = DEFAULT_NORM_TOL
) -> bool:
    """Return True if two normalized pure states represent the same physical ray (|<a|b>| == 1)."""
    tol_val = _validate_real_number(tol, "tol")
    if tol_val < 0.0:
        raise ValueError("tol must be non-negative.")
    vec_a = parse_state_vector(state_a, "state_a")
    vec_b = parse_state_vector(state_b, "state_b")
    if len(vec_a) != len(vec_b):
        raise ValueError("State dimensions must match.")
    if not is_normalized(vec_a, tol_val) or not is_normalized(vec_b, tol_val):
        raise ValueError("Both states must be normalized within tol.")
    overlap = abs(sum(a.conjugate() * b for a, b in zip(vec_a, vec_b)))
    return abs(overlap - 1.0) <= tol_val


def relative_phase_single_qubit(state: StateVectorInput, zero_tol: float = 1e-12) -> float:
    """Return relative phase arg(beta) - arg(alpha) in (-pi, pi] for a single-qubit state."""
    ztol = _validate_real_number(zero_tol, "zero_tol")
    if ztol < 0.0:
        raise ValueError("zero_tol must be non-negative.")
    vec = parse_state_vector(state, "state")
    if len(vec) != 2:
        raise ValueError("relative_phase_single_qubit requires a 2-dimensional state vector.")
    alpha, beta = vec
    if abs(alpha) <= ztol or abs(beta) <= ztol:
        raise ValueError("Relative phase is undefined when either amplitude is zero.")
    return float(cmath.phase(beta * alpha.conjugate()))
