import pytest
import sympy as sp

from app.engine.matrices import functions as matrices


def test_create_matrix():
    result = matrices.create_matrix([[1, 2], [3, 4]])
    assert result == sp.Matrix([[1, 2], [3, 4]])


def test_add_matrices():
    result = matrices.add_matrices([[1, 2]], [[3, 4]])
    assert result == sp.Matrix([[4, 6]])


def test_subtract_matrices():
    result = matrices.subtract_matrices([[5, 6]], [[2, 3]])
    assert result == sp.Matrix([[3, 3]])


def test_multiply_matrices():
    result = matrices.multiply_matrices(
        [[1, 2], [3, 4]],
        [[5, 6], [7, 8]],
    )
    assert result == sp.Matrix([[19, 22], [43, 50]])


def test_scalar_multiply():
    result = matrices.scalar_multiply([[1, 2]], 3)
    assert result == sp.Matrix([[3, 6]])


def test_transpose_matrix():
    result = matrices.transpose_matrix([[1, 2], [3, 4]])
    assert result == sp.Matrix([[1, 3], [2, 4]])


def test_determinant():
    assert matrices.determinant([[1, 2], [3, 4]]) == -2


def test_inverse_matrix():
    result = matrices.inverse_matrix([[1, 2], [3, 4]])
    assert result == sp.Matrix([[-2, 1], [sp.Rational(3, 2), -sp.Rational(1, 2)]])


def test_matrix_trace():
    assert matrices.matrix_trace([[1, 2], [3, 4]]) == 5


def test_matrix_rank():
    assert matrices.matrix_rank([[1, 2], [2, 4]]) == 1


def test_identity_matrix():
    assert matrices.identity_matrix(2) == sp.eye(2)


def test_matrix_power():
    result = matrices.matrix_power([[1, 2], [3, 4]], 2)
    assert result == sp.Matrix([[7, 10], [15, 22]])


def test_solve_linear_system():
    result = matrices.solve_linear_system(
        [[2, 1], [1, -1]],
        [5, 1],
    )
    assert result == sp.Matrix([[2], [1]])


def test_eigenvalues():
    result = matrices.eigenvalues([[2, 0], [0, 3]])
    assert result == {2: 1, 3: 1}


def test_eigenvectors():
    result = matrices.eigenvectors([[2, 0], [0, 3]])
    assert len(result) == 2


def test_reject_invalid_matrix_size():
    with pytest.raises(ValueError):
        matrices.identity_matrix(0)


def test_reject_singular_inverse():
    with pytest.raises(ValueError):
        matrices.inverse_matrix([[1, 2], [2, 4]])


def test_reject_non_square_matrix_power():
    with pytest.raises(ValueError):
        matrices.matrix_power([[1, 2, 3], [4, 5, 6]], 2)
