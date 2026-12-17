"""Educational computational models for Concept 04: Qubits.

Concept ID: quantum.fundamentals.qubits
Version: 0.1.0
Conventions:
- Single-qubit computational basis: |0> = [1, 0]^T, |1> = [0, 1]^T.
- Bloch sphere parameterization: |psi> = cos(theta/2)|0> + exp(i*phi)*sin(theta/2)|1>,
  with theta in [0, pi], phi in [0, 2*pi). At poles (|0> and |1>), phi is degenerate
  and conventionally returned as 0.0.
- Bloch vector: r = (2 Re(alpha^* beta), 2 Im(alpha^* beta), |alpha|^2 - |beta|^2)
  = (<X>, <Y>, <Z>), satisfying ||r|| = 1 for pure states.
- Two-qubit tensor product ordering (big-endian / lexicographical):
  |00>, |01>, |10>, |11> where left bit is qubit A and right bit is qubit B.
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


def _parse_qubit_state(state: StateVectorInput, dim: int, tol: float, name: str = "state") -> List[complex]:
    if not isinstance(state, (list, tuple)) or len(state) != dim:
        raise ValueError(f"{name} must be a sequence of length {dim}.")
    vec = [parse_complex(entry, f"{name}[{i}]") for i, entry in enumerate(state)]
    nsq = sum(z.real * z.real + z.imag * z.imag for z in vec)
    if abs(nsq - 1.0) > tol:
        raise ValueError(f"{name} is not normalized within tolerance {tol}: norm^2 = {nsq}.")
    return vec


def qubit_from_bloch_angles(theta: float, phi: float) -> List[ComplexDict]:
    """Construct pure single-qubit state cos(theta/2)|0> + exp(i*phi)*sin(theta/2)|1>."""
    th = _validate_real(theta, "theta")
    ph = _validate_real(phi, "phi")
    if th < 0.0 or th > math.pi:
        raise ValueError(f"Polar angle theta must lie in [0, pi], got {th}.")
    alpha = complex(math.cos(th / 2.0), 0.0)
    beta = cmath.exp(1j * ph) * math.sin(th / 2.0)
    return [serialize_complex(alpha), serialize_complex(beta)]


def bloch_vector(state: StateVectorInput, norm_tol: float = DEFAULT_TOL) -> Dict[str, float]:
    """Compute Bloch sphere coordinates (rx, ry, rz) and radius for a normalized pure single qubit."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    alpha, beta = _parse_qubit_state(state, 2, tol)
    prod = alpha.conjugate() * beta
    rx = 2.0 * prod.real
    ry = 2.0 * prod.imag
    rz = (alpha.real * alpha.real + alpha.imag * alpha.imag) - (beta.real * beta.real + beta.imag * beta.imag)
    radius = math.hypot(rx, ry, rz)
    return {"rx": float(rx), "ry": float(ry), "rz": float(rz), "radius": float(radius)}


def bloch_angles_from_state(
    state: StateVectorInput, norm_tol: float = DEFAULT_TOL, pole_tol: float = 1e-12
) -> Dict[str, float]:
    """Extract canonical Bloch angles (theta in [0, pi], phi in [0, 2*pi)) from a pure qubit state."""
    ptol = _validate_real(pole_tol, "pole_tol")
    if ptol < 0.0:
        raise ValueError("pole_tol must be non-negative.")
    bv = bloch_vector(state, norm_tol)
    rz_clamped = max(-1.0, min(1.0, bv["rz"]))
    theta = math.acos(rz_clamped)
    if math.hypot(bv["rx"], bv["ry"]) <= ptol:
        phi = 0.0
    else:
        phi = math.atan2(bv["ry"], bv["rx"]) % (2.0 * math.pi)
        if abs(phi - 2.0 * math.pi) <= ptol:
            phi = 0.0
    return {"theta": float(theta), "phi": float(phi)}


def pauli_expectations(state: StateVectorInput, norm_tol: float = DEFAULT_TOL) -> Dict[str, float]:
    """Compute expectation values <I>, <X>, <Y>, <Z> directly from Pauli operator action."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    a, b = _parse_qubit_state(state, 2, tol)
    exp_i = (a.conjugate() * a + b.conjugate() * b).real
    exp_x = (a.conjugate() * b + b.conjugate() * a).real
    exp_y = (a.conjugate() * (-1j * b) + b.conjugate() * (1j * a)).real
    exp_z = (a.conjugate() * a - b.conjugate() * b).real
    return {"I": float(exp_i), "X": float(exp_x), "Y": float(exp_y), "Z": float(exp_z)}


def basis_measurement_probabilities(
    state: StateVectorInput, basis: str = "Z", norm_tol: float = DEFAULT_TOL
) -> Dict[str, float]:
    """Compute single-qubit projective measurement probabilities in the Z, X, or Y Pauli basis."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    if not isinstance(basis, str):
        raise TypeError("basis must be a string: 'Z', 'X', or 'Y'.")
    a, b = _parse_qubit_state(state, 2, tol)
    key = basis.upper()
    if key == "Z":
        return {"0": float(abs(a) ** 2), "1": float(abs(b) ** 2)}
    if key == "X":
        c_plus = INV_SQRT2 * (a + b)
        c_minus = INV_SQRT2 * (a - b)
        return {"+": float(abs(c_plus) ** 2), "-": float(abs(c_minus) ** 2)}
    if key == "Y":
        c_pi = INV_SQRT2 * (a - 1j * b)
        c_mi = INV_SQRT2 * (a + 1j * b)
        return {"+i": float(abs(c_pi) ** 2), "-i": float(abs(c_mi) ** 2)}
    raise ValueError(f"Unsupported basis '{basis}'. Choose 'Z', 'X', or 'Y'.")


def tensor_product_states(
    state_a: StateVectorInput, state_b: StateVectorInput, norm_tol: float = DEFAULT_TOL
) -> List[ComplexDict]:
    """Compute two-qubit tensor product |psi_A> (x) |psi_B> in big-endian basis [|00>,|01>,|10>,|11>]."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    va = _parse_qubit_state(state_a, 2, tol, "state_a")
    vb = _parse_qubit_state(state_b, 2, tol, "state_b")
    out = [
        va[0] * vb[0],
        va[0] * vb[1],
        va[1] * vb[0],
        va[1] * vb[1],
    ]
    return [serialize_complex(z) for z in out]


def two_qubit_probabilities(state_ab: StateVectorInput, norm_tol: float = DEFAULT_TOL) -> Dict[str, float]:
    """Return computational-basis probabilities {'00', '01', '10', '11'} for a normalized two-qubit state."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    vec = _parse_qubit_state(state_ab, 4, tol, "state_ab")
    labels = ("00", "01", "10", "11")
    return {lbl: float(abs(z) ** 2) for lbl, z in zip(labels, vec)}
