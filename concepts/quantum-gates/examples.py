"""Educational computational models for Concept 05: Quantum Gates.

Concept ID: quantum.fundamentals.quantum-gates
Version: 0.1.0
Conventions:
- Idealized linear unitary operators on 2D (single-qubit) or 4D (two-qubit) Hilbert spaces.
- Two-qubit computational basis ordering: |00>, |01>, |10>, |11> (qubit A = left/control,
  qubit B = right/target for canonical CNOT_{A->B}).
- Matrix-vector action is right-to-left: applying gate U_1 then U_2 yields (U_2 U_1)|psi>.
- compose_gates accepts gates in chronological circuit (left-to-right) order [U_1, U_2, ...]
  and returns U_m ... U_2 U_1.
- Complex numbers serialized as {"real": float, "imag": float}.
- Mathematical gate models only; no hardware instructions or calibration logic.
- Python 3 standard library only; offline, deterministic, no import side effects.
"""

from __future__ import annotations

import cmath
import math
from typing import Dict, List, Optional, Sequence, Union

ComplexDict = Dict[str, float]
ComplexLike = Union[complex, ComplexDict]
StateVectorInput = Sequence[ComplexLike]
MatrixInput = Sequence[Sequence[ComplexLike]]

ALLOWED_DIMENSIONS = (2, 4)
DEFAULT_TOL = 1e-9
INV_SQRT2 = 1.0 / math.sqrt(2.0)


def _validate_real(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def parse_complex(value: ComplexLike, name: str = "entry") -> complex:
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


def _parse_matrix(matrix: MatrixInput, name: str = "matrix") -> List[List[complex]]:
    if not isinstance(matrix, (list, tuple)) or len(matrix) not in ALLOWED_DIMENSIONS:
        raise ValueError(f"{name} must be a square 2x2 or 4x4 matrix.")
    dim = len(matrix)
    out: List[List[complex]] = []
    for r_idx, row in enumerate(matrix):
        if not isinstance(row, (list, tuple)) or len(row) != dim:
            raise ValueError(f"{name} row {r_idx} must have length {dim}.")
        out.append([parse_complex(x, f"{name}[{r_idx}][{c_idx}]") for c_idx, x in enumerate(row)])
    return out


def _serialize_matrix(mat: Sequence[Sequence[complex]]) -> List[List[ComplexDict]]:
    return [[serialize_complex(z) for z in row] for row in mat]


def _parse_state(state: StateVectorInput, dim: int, tol: float, name: str = "state") -> List[complex]:
    if not isinstance(state, (list, tuple)) or len(state) != dim:
        raise ValueError(f"{name} must have length {dim}.")
    vec = [parse_complex(x, f"{name}[{i}]") for i, x in enumerate(state)]
    nsq = sum(z.real * z.real + z.imag * z.imag for z in vec)
    if abs(nsq - 1.0) > tol:
        raise ValueError(f"{name} is not normalized within tolerance {tol}: norm^2 = {nsq}.")
    return vec


def _mat_mul_raw(a: Sequence[Sequence[complex]], b: Sequence[Sequence[complex]]) -> List[List[complex]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def _dagger_raw(mat: Sequence[Sequence[complex]]) -> List[List[complex]]:
    n = len(mat)
    return [[mat[j][i].conjugate() for j in range(n)] for i in range(n)]


def get_standard_gate(name: str, phi: Optional[float] = None) -> List[List[ComplexDict]]:
    """Return the matrix representation of standard 1-qubit gates (I,X,Y,Z,H,S,T,P) or 2-qubit CNOT."""
    if not isinstance(name, str):
        raise TypeError("name must be a string.")
    key = name.upper()
    if key == "I":
        mat = [[1 + 0j, 0j], [0j, 1 + 0j]]
    elif key == "X":
        mat = [[0j, 1 + 0j], [1 + 0j, 0j]]
    elif key == "Y":
        mat = [[0j, -1j], [1j, 0j]]
    elif key == "Z":
        mat = [[1 + 0j, 0j], [0j, -1 + 0j]]
    elif key == "H":
        mat = [[INV_SQRT2 + 0j, INV_SQRT2 + 0j], [INV_SQRT2 + 0j, -INV_SQRT2 + 0j]]
    elif key == "S":
        mat = [[1 + 0j, 0j], [0j, 1j]]
    elif key == "T":
        mat = [[1 + 0j, 0j], [0j, cmath.exp(1j * math.pi / 4.0)]]
    elif key == "P":
        if phi is None:
            raise ValueError("Phase gate 'P' requires a real angle phi (radians).")
        angle = _validate_real(phi, "phi")
        mat = [[1 + 0j, 0j], [0j, cmath.exp(1j * angle)]]
    elif key == "CNOT":
        mat = [
            [1 + 0j, 0j, 0j, 0j],
            [0j, 1 + 0j, 0j, 0j],
            [0j, 0j, 0j, 1 + 0j],
            [0j, 0j, 1 + 0j, 0j],
        ]
    else:
        raise ValueError(f"Unsupported standard gate '{name}'.")
    return _serialize_matrix(mat)


def hermitian_conjugate(matrix: MatrixInput) -> List[List[ComplexDict]]:
    """Compute the Hermitian conjugate (conjugate transpose) U^dagger."""
    mat = _parse_matrix(matrix)
    return _serialize_matrix(_dagger_raw(mat))


def matrix_multiply(mat_a: MatrixInput, mat_b: MatrixInput) -> List[List[ComplexDict]]:
    """Multiply two square complex matrices A * B (dim 2x2 or 4x4)."""
    a = _parse_matrix(mat_a, "mat_a")
    b = _parse_matrix(mat_b, "mat_b")
    if len(a) != len(b):
        raise ValueError(f"Matrix dimensions must match: {len(a)} != {len(b)}.")
    return _serialize_matrix(_mat_mul_raw(a, b))


def is_unitary(matrix: MatrixInput, tol: float = DEFAULT_TOL) -> bool:
    """Return True if U^dagger U = I and U U^dagger = I within elementwise tolerance tol."""
    t = _validate_real(tol, "tol")
    if t < 0.0:
        raise ValueError("tol must be non-negative.")
    mat = _parse_matrix(matrix)
    dag = _dagger_raw(mat)
    n = len(mat)
    left = _mat_mul_raw(dag, mat)
    right = _mat_mul_raw(mat, dag)
    for i in range(n):
        for j in range(n):
            target = 1.0 if i == j else 0.0
            if abs(left[i][j] - target) > t or abs(right[i][j] - target) > t:
                return False
    return True


def apply_gate(
    gate_matrix: MatrixInput,
    state: StateVectorInput,
    norm_tol: float = DEFAULT_TOL,
    unitarity_tol: float = DEFAULT_TOL,
) -> List[ComplexDict]:
    """Apply a validated unitary gate U to a validated normalized state vector |psi>."""
    ntol = _validate_real(norm_tol, "norm_tol")
    utol = _validate_real(unitarity_tol, "unitarity_tol")
    if ntol < 0.0 or utol < 0.0:
        raise ValueError("Tolerances must be non-negative.")
    mat = _parse_matrix(gate_matrix, "gate_matrix")
    if not is_unitary(mat, utol):
        raise ValueError(f"gate_matrix is not unitary within tolerance {utol}.")
    vec = _parse_state(state, len(mat), ntol, "state")
    out = [sum(mat[i][j] * vec[j] for j in range(len(vec))) for i in range(len(vec))]
    return [serialize_complex(z) for z in out]


def compose_gates(
    gate_sequence: Sequence[MatrixInput], unitarity_tol: float = DEFAULT_TOL
) -> List[List[ComplexDict]]:
    """Compose gates given in circuit (chronological left-to-right) order [U_1, U_2, ..., U_m]."""
    utol = _validate_real(unitarity_tol, "unitarity_tol")
    if utol < 0.0:
        raise ValueError("unitarity_tol must be non-negative.")
    if not isinstance(gate_sequence, (list, tuple)) or len(gate_sequence) == 0:
        raise ValueError("gate_sequence must be a non-empty list of unitary matrices.")
    mats = [_parse_matrix(g, f"gate_sequence[{i}]") for i, g in enumerate(gate_sequence)]
    dim = len(mats[0])
    for idx, m in enumerate(mats):
        if len(m) != dim:
            raise ValueError(f"All gates in gate_sequence must share dimension {dim}.")
        if not is_unitary(m, utol):
            raise ValueError(f"gate_sequence[{idx}] is not unitary within tolerance {utol}.")
    acc = mats[0]
    for nxt in mats[1:]:
        acc = _mat_mul_raw(nxt, acc)
    return _serialize_matrix(acc)


def tensor_product_gates(gate_a: MatrixInput, gate_b: MatrixInput) -> List[List[ComplexDict]]:
    """Compute the 4x4 Kronecker product U_A (x) U_B for two 2x2 single-qubit gates."""
    a = _parse_matrix(gate_a, "gate_a")
    b = _parse_matrix(gate_b, "gate_b")
    if len(a) != 2 or len(b) != 2:
        raise ValueError("tensor_product_gates requires two 2x2 single-qubit gate matrices.")
    out = [[0j] * 4 for _ in range(4)]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                for l in range(2):
                    out[2 * i + k][2 * j + l] = a[i][j] * b[k][l]
    return _serialize_matrix(out)


def verify_norm_preservation(
    gate_matrix: MatrixInput, state: StateVectorInput, tol: float = DEFAULT_TOL
) -> Dict[str, Union[float, bool]]:
    """Verify explicitly that ||U|psi>|| == ||psi|| for a unitary gate."""
    t = _validate_real(tol, "tol")
    if t < 0.0:
        raise ValueError("tol must be non-negative.")
    mat = _parse_matrix(gate_matrix, "gate_matrix")
    vec = _parse_state(state, len(mat), t, "state")
    in_norm = math.hypot(*[val for z in vec for val in (z.real, z.imag)])
    out_serialized = apply_gate(gate_matrix, state, t, t)
    out_vec = [parse_complex(z) for z in out_serialized]
    out_norm = math.hypot(*[val for z in out_vec for val in (z.real, z.imag)])
    diff = abs(out_norm - in_norm)
    return {
        "input_norm": float(in_norm),
        "output_norm": float(out_norm),
        "norm_difference": float(diff),
        "preserved": bool(diff <= t),
    }


def create_bell_state_via_gates(input_bits: str = "00") -> List[ComplexDict]:
    """Apply CNOT_{A->B} (H (x) I) to computational basis state |ab> to produce a Bell state."""
    basis_map = {
        "00": [1 + 0j, 0j, 0j, 0j],
        "01": [0j, 1 + 0j, 0j, 0j],
        "10": [0j, 0j, 1 + 0j, 0j],
        "11": [0j, 0j, 0j, 1 + 0j],
    }
    if not isinstance(input_bits, str) or input_bits not in basis_map:
        raise ValueError("input_bits must be one of '00', '01', '10', '11'.")
    h_kron_i = tensor_product_gates(get_standard_gate("H"), get_standard_gate("I"))
    cnot = get_standard_gate("CNOT")
    circuit = compose_gates([h_kron_i, cnot])
    return apply_gate(circuit, [serialize_complex(z) for z in basis_map[input_bits]])
