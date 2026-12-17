"""Educational computational models for Concept 03: Measurement.

Concept ID: quantum.fundamentals.measurement
Version: 0.1.0
Conventions:
- Idealized projective measurements on 2D (one-qubit) or 4D (two-qubit) pure states.
- Complex numbers serialized as {"real": float, "imag": float}.
- Variance is computed via the centered norm ||(A - <A>I)|psi>||^2 to avoid
  catastrophic cancellation near eigenstates (where <A^2> - <A>^2 loses precision).
- Optional synthetic shot sampling uses an isolated fixed-seed random.Random instance
  and explicitly distinguishes theoretical probabilities from sampled frequencies.
- Python 3 standard library only; offline, deterministic, no import side effects.
"""

from __future__ import annotations

import math
import random
from typing import Dict, List, Sequence, Union

ComplexDict = Dict[str, float]
ComplexLike = Union[complex, ComplexDict]
StateVectorInput = Sequence[ComplexLike]
MatrixInput = Sequence[Sequence[ComplexLike]]

ALLOWED_DIMENSIONS = (2, 4)
DEFAULT_TOL = 1e-9


def _validate_real(value: object, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value}.")
    return result


def parse_complex(value: ComplexLike, name: str = "value") -> complex:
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


def _norm_sq(vec: Sequence[complex]) -> float:
    return sum(z.real * z.real + z.imag * z.imag for z in vec)


def _inner(bra: Sequence[complex], ket: Sequence[complex]) -> complex:
    return sum(b.conjugate() * k for b, k in zip(bra, ket))


def _validate_normalized_state(state: StateVectorInput, tol: float, name: str = "state") -> List[complex]:
    vec = parse_state_vector(state, name)
    nsq = _norm_sq(vec)
    if abs(nsq - 1.0) > tol:
        raise ValueError(f"{name} is not normalized within tolerance {tol}: norm^2 = {nsq}.")
    return vec


def _validate_orthonormal_basis(
    basis_states: Sequence[StateVectorInput], dim: int, tol: float
) -> List[List[complex]]:
    if not isinstance(basis_states, (list, tuple)) or len(basis_states) != dim:
        raise ValueError(f"basis_states must contain exactly {dim} basis vectors for dimension {dim}.")
    basis = [parse_state_vector(b, f"basis_states[{i}]") for i, b in enumerate(basis_states)]
    for i, bi in enumerate(basis):
        if len(bi) != dim:
            raise ValueError(f"Basis vector {i} has dimension {len(bi)}, expected {dim}.")
        for j, bj in enumerate(basis):
            expected = 1.0 if i == j else 0.0
            if abs(_inner(bi, bj) - expected) > tol:
                raise ValueError(f"basis_states is not orthonormal within tolerance {tol} at pair ({i}, {j}).")
    return basis


def _parse_hermitian_matrix(matrix: MatrixInput, dim: int, tol: float, name: str) -> List[List[complex]]:
    if not isinstance(matrix, (list, tuple)) or len(matrix) != dim:
        raise ValueError(f"{name} must be a {dim}x{dim} matrix.")
    mat: List[List[complex]] = []
    for r_idx, row in enumerate(matrix):
        if not isinstance(row, (list, tuple)) or len(row) != dim:
            raise ValueError(f"{name} row {r_idx} must have length {dim}.")
        mat.append([parse_complex(entry, f"{name}[{r_idx}][{c_idx}]") for c_idx, entry in enumerate(row)])
    for i in range(dim):
        for j in range(dim):
            if abs(mat[i][j] - mat[j][i].conjugate()) > tol:
                raise ValueError(f"{name} is not Hermitian within tolerance {tol} at entry ({i}, {j}).")
    return mat


def _mat_vec(mat: Sequence[Sequence[complex]], vec: Sequence[complex]) -> List[complex]:
    return [sum(row[j] * vec[j] for j in range(len(vec))) for row in mat]


def _mat_mul(a: Sequence[Sequence[complex]], b: Sequence[Sequence[complex]]) -> List[List[complex]]:
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def projective_probabilities(
    state: StateVectorInput,
    basis_states: Sequence[StateVectorInput],
    norm_tol: float = DEFAULT_TOL,
) -> List[float]:
    """Compute Born-rule probabilities p_k = |<b_k|psi>|^2 in an orthonormal basis."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    vec = _validate_normalized_state(state, tol)
    basis = _validate_orthonormal_basis(basis_states, len(vec), tol)
    return [float(abs(_inner(b, vec)) ** 2) for b in basis]


def post_measurement_state(
    state: StateVectorInput,
    outcome_index: int,
    basis_states: Sequence[StateVectorInput],
    norm_tol: float = DEFAULT_TOL,
    zero_prob_tol: float = 1e-12,
) -> List[ComplexDict]:
    """Return normalized conditional post-measurement state for a non-degenerate basis outcome."""
    tol = _validate_real(norm_tol, "norm_tol")
    ztol = _validate_real(zero_prob_tol, "zero_prob_tol")
    if tol < 0.0 or ztol < 0.0:
        raise ValueError("Tolerances must be non-negative.")
    if isinstance(outcome_index, bool) or not isinstance(outcome_index, int):
        raise TypeError("outcome_index must be an integer.")
    vec = _validate_normalized_state(state, tol)
    basis = _validate_orthonormal_basis(basis_states, len(vec), tol)
    if outcome_index < 0 or outcome_index >= len(vec):
        raise ValueError(f"outcome_index {outcome_index} out of range for dimension {len(vec)}.")
    amp = _inner(basis[outcome_index], vec)
    prob = amp.real * amp.real + amp.imag * amp.imag
    if prob <= ztol:
        raise ValueError(
            f"Outcome index {outcome_index} has zero probability (p={prob}); conditional post-measurement state is undefined."
        )
    phase_factor = amp / math.sqrt(prob)
    return [serialize_complex(phase_factor * entry) for entry in basis[outcome_index]]


def observable_statistics(
    state: StateVectorInput,
    observable_matrix: MatrixInput,
    norm_tol: float = DEFAULT_TOL,
) -> Dict[str, float]:
    """Compute <A>, <A^2>, centered variance ||(A - <A>I)|psi>||^2, and Delta A."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    vec = _validate_normalized_state(state, tol)
    mat = _parse_hermitian_matrix(observable_matrix, len(vec), tol, "observable_matrix")
    a_vec = _mat_vec(mat, vec)
    a2_vec = _mat_vec(mat, a_vec)
    mean = _inner(vec, a_vec).real
    second_moment = _inner(vec, a2_vec).real
    centered = [av - mean * v for av, v in zip(a_vec, vec)]
    comps: List[float] = []
    for z in centered:
        comps.append(z.real)
        comps.append(z.imag)
    std_dev = math.hypot(*comps)
    variance = std_dev * std_dev
    return {
        "expectation_value": float(mean),
        "second_moment": float(second_moment),
        "variance": float(variance),
        "std_dev": float(std_dev),
    }


def robertson_uncertainty_check(
    state: StateVectorInput,
    op_a: MatrixInput,
    op_b: MatrixInput,
    norm_tol: float = DEFAULT_TOL,
) -> Dict[str, Union[float, bool]]:
    """Evaluate Delta A * Delta B and the Robertson lower bound 0.5 * |<[A, B]>|."""
    tol = _validate_real(norm_tol, "norm_tol")
    if tol < 0.0:
        raise ValueError("norm_tol must be non-negative.")
    vec = _validate_normalized_state(state, tol)
    dim = len(vec)
    mat_a = _parse_hermitian_matrix(op_a, dim, tol, "op_a")
    mat_b = _parse_hermitian_matrix(op_b, dim, tol, "op_b")
    stats_a = observable_statistics(vec, mat_a, tol)
    stats_b = observable_statistics(vec, mat_b, tol)
    ab = _mat_mul(mat_a, mat_b)
    ba = _mat_mul(mat_b, mat_a)
    comm = [[ab[i][j] - ba[i][j] for j in range(dim)] for i in range(dim)]
    comm_exp = _inner(vec, _mat_vec(comm, vec))
    lower_bound = 0.5 * abs(comm_exp)
    product = stats_a["std_dev"] * stats_b["std_dev"]
    return {
        "std_dev_a": float(stats_a["std_dev"]),
        "std_dev_b": float(stats_b["std_dev"]),
        "uncertainty_product": float(product),
        "robertson_lower_bound": float(lower_bound),
        "satisfies_bound": bool(product + 1e-12 >= lower_bound),
    }


def sequential_measurement_probabilities(
    state: StateVectorInput,
    basis_1: Sequence[StateVectorInput],
    outcome_index_1: int,
    basis_2: Sequence[StateVectorInput],
    norm_tol: float = DEFAULT_TOL,
) -> Dict[str, object]:
    """Compute conditional probabilities in basis_2 after obtaining outcome_index_1 in basis_1."""
    tol = _validate_real(norm_tol, "norm_tol")
    p1_list = projective_probabilities(state, basis_1, tol)
    post = post_measurement_state(state, outcome_index_1, basis_1, tol)
    p2_list = projective_probabilities(post, basis_2, tol)
    return {
        "first_outcome_probability": float(p1_list[outcome_index_1]),
        "post_measurement_state": post,
        "second_basis_probabilities": p2_list,
    }


def simulate_measurement_shots(
    state: StateVectorInput,
    basis_states: Sequence[StateVectorInput],
    num_shots: int,
    seed: int = 42,
    norm_tol: float = DEFAULT_TOL,
) -> Dict[str, object]:
    """Optional deterministic synthetic sampling distinguishing Born probabilities from sampled frequencies."""
    if isinstance(num_shots, bool) or not isinstance(num_shots, int) or num_shots < 1 or num_shots > 100000:
        raise ValueError("num_shots must be an integer between 1 and 100000.")
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise TypeError("seed must be an integer.")
    probs = projective_probabilities(state, basis_states, norm_tol)
    rng = random.Random(seed)
    counts = [0] * len(probs)
    cumulative: List[float] = []
    running = 0.0
    for p in probs:
        running += p
        cumulative.append(running)
    cumulative[-1] = 1.0
    for _ in range(num_shots):
        u = rng.random()
        for idx, thresh in enumerate(cumulative):
            if u < thresh or idx == len(cumulative) - 1:
                counts[idx] += 1
                break
    freqs = [cnt / num_shots for cnt in counts]
    return {
        "seed": seed,
        "num_shots": num_shots,
        "theoretical_probabilities": probs,
        "counts": counts,
        "empirical_frequencies": freqs,
    }
