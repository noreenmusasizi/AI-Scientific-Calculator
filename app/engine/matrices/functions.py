import sympy as sp


def create_matrix(data):
    """Create a matrix from a list of rows."""
    try:
        matrix = sp.Matrix(data)
    except (TypeError, ValueError) as error:
        raise ValueError("Invalid matrix data.") from error

    if matrix.rows == 0 or matrix.cols == 0:
        raise ValueError("Matrix cannot be empty.")

    return matrix


def add_matrices(a, b):
    """Add two matrices."""
    return create_matrix(a) + create_matrix(b)


def subtract_matrices(a, b):
    """Subtract two matrices."""
    return create_matrix(a) - create_matrix(b)


def multiply_matrices(a, b):
    """Multiply two matrices."""
    return create_matrix(a) * create_matrix(b)


def scalar_multiply(matrix, scalar):
    """Multiply a matrix by a scalar."""
    return create_matrix(matrix) * scalar


def transpose_matrix(matrix):
    """Calculate the transpose."""
    return create_matrix(matrix).T


def determinant(matrix):
    """Calculate the determinant."""
    return create_matrix(matrix).det()


def inverse_matrix(matrix):
    """Calculate the inverse."""
    matrix = create_matrix(matrix)

    if matrix.rows != matrix.cols:
        raise ValueError("Only square matrices can be inverted.")

    if matrix.det() == 0:
        raise ValueError("Singular matrix has no inverse.")

    return matrix.inv()


def matrix_trace(matrix):
    """Calculate the trace."""
    return create_matrix(matrix).trace()


def matrix_rank(matrix):
    """Calculate the rank."""
    return create_matrix(matrix).rank()


def identity_matrix(size):
    """Create an identity matrix."""
    if not isinstance(size, int) or isinstance(size, bool) or size <= 0:
        raise ValueError("Matrix size must be a positive integer.")

    return sp.eye(size)


def matrix_power(matrix, exponent):
    """Raise a square matrix to a given integer power."""
    matrix = create_matrix(matrix)

    if matrix.rows != matrix.cols:
        raise ValueError("Matrix powers require a square matrix.")

    if not isinstance(exponent, int) or isinstance(exponent, bool):
        raise ValueError("Matrix exponent must be an integer.")

    return matrix ** exponent


def solve_linear_system(a, b):
    """Solve a system represented by AX = B."""
    a = create_matrix(a)
    b = sp.Matrix(b)

    if a.rows != a.cols:
        raise ValueError("Coefficient matrix must be square.")

    if b.rows != a.rows:
        raise ValueError("Incompatible dimensions for AX = B.")

    if a.det() == 0:
        raise ValueError("Coefficient matrix must be invertible.")

    return a.LUsolve(b)


def eigenvalues(matrix):
    """Calculate matrix eigenvalues."""
    matrix = create_matrix(matrix)

    if matrix.rows != matrix.cols:
        raise ValueError("Eigenvalues require a square matrix.")

    return matrix.eigenvals()


def eigenvectors(matrix):
    """Calculate matrix eigenvectors."""
    matrix = create_matrix(matrix)

    if matrix.rows != matrix.cols:
        raise ValueError("Eigenvectors require a square matrix.")

    return matrix.eigenvects()
