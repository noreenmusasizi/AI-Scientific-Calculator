import sympy as sp

def create_vector(components):
    if isinstance(components, sp.MatrixBase):
        vector = components

        if vector.cols != 1:
            raise ValueError("Vector must be a column vector.")

        if vector.rows not in (2, 3):
            raise ValueError("Only 2D and 3D vectors are supported.")

        return vector.applyfunc(sp.sympify)

    if not isinstance(components, (list, tuple)):
        raise ValueError("Vector components must be a list or tuple.")

    if len(components) not in (2, 3):
        raise ValueError("Only 2D and 3D vectors are supported.")

    return sp.Matrix([sp.sympify(value) for value in components])

def add_vectors(first, second):
    first = create_vector(first)
    second = create_vector(second)
    return first + second


def subtract_vectors(first, second):
    first = create_vector(first)
    second = create_vector(second)

    if first.shape != second.shape:
        raise ValueError("Vectors must have the same dimensions.")

    return first - second


def scalar_multiply(vector, scalar):
    vector = create_vector(vector)
    return vector * sp.sympify(scalar)


def dot_product(first, second):
    first = create_vector(first)
    second = create_vector(second)

    if first.shape != second.shape:
        raise ValueError("Vectors must have the same dimensions.")

    return first.dot(second)


def cross_product(first, second):
    first = create_vector(first)
    second = create_vector(second)

    if first.rows != 3 or second.rows != 3:
        raise ValueError("Cross product requires two 3D vectors.")

    return first.cross(second)


def magnitude(vector):
    vector = create_vector(vector)
    return sp.sqrt(vector.dot(vector))


def unit_vector(vector):
    vector = create_vector(vector)
    length = magnitude(vector)

    if length == 0:
        raise ValueError("Zero vector has no unit vector.")

    return sp.simplify(vector / length)


def angle_between(first, second):
    first = create_vector(first)
    second = create_vector(second)

    if first.shape != second.shape:
        raise ValueError("Vectors must have the same dimensions.")

    denominator = magnitude(first) * magnitude(second)

    if denominator == 0:
        raise ValueError("Angle is undefined for a zero vector.")

    cosine = first.dot(second) / denominator

    return sp.acos(cosine)


def vector_components(vector):
    vector = create_vector(vector)
    return list(vector)


def normalize_vector(vector):
    return unit_vector(vector)
