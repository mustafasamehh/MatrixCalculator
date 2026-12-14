"""Exact linear algebra operations for the Matrix Calculator."""

import re
import sympy as sp


_NUMBER = re.compile(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:/[+-]?\d+)?")


def parse_number(value):
    """Accept integers, decimals and integer fractions without evaluating code."""
    text = str(value).strip()
    if len(text) > 80 or not _NUMBER.fullmatch(text):
        raise ValueError("Enter an integer, decimal or fraction (e.g. -2, 0.5, 3/4).")
    try:
        if "/" in text:
            numerator, denominator = text.split("/")
            if "." in numerator:
                raise ValueError("Use integer fractions, such as 3/4.")
            if int(denominator) == 0:
                raise ValueError("A fraction cannot have a zero denominator.")
            return sp.Rational(int(numerator), int(denominator))
        return sp.Rational(text)
    except (TypeError, ZeroDivisionError) as exc:
        raise ValueError("Invalid number.") from exc


def make_matrix(values):
    """Convert a rectangular grid of strings to an exact SymPy matrix."""
    if not values or not values[0] or any(len(row) != len(values[0]) for row in values):
        raise ValueError("The matrix must have at least one row and column, with equal row lengths.")
    parsed = []
    for i, row in enumerate(values, 1):
        parsed_row = []
        for j, value in enumerate(row, 1):
            try:
                parsed_row.append(parse_number(value))
            except ValueError as exc:
                raise ValueError(f"Row {i}, column {j}: {exc}") from exc
        parsed.append(parsed_row)
    return sp.Matrix(parsed)


def require_square(matrix):
    if matrix.rows != matrix.cols:
        raise ValueError("This operation requires a square matrix.")


def transpose(matrix):
    return matrix.T


def determinant(matrix):
    require_square(matrix)
    return matrix.det()


def inverse(matrix):
    require_square(matrix)
    if matrix.det() == 0:
        raise ValueError("This matrix is singular (determinant = 0), so it has no inverse.")
    return matrix.inv()


def solve_system(matrix, vector):
    """Return (status, solution column, free parameters) for AX = B."""
    if vector.rows != matrix.rows or vector.cols != 1:
        raise ValueError("B must be a column vector with the same number of rows as A.")
    try:
        solution, parameters = matrix.gauss_jordan_solve(vector)
    except ValueError:
        return "inconsistent", None, ()
    if parameters.rows:
        return "infinite", solution, tuple(parameters)
    return "unique", solution, ()


def eigenvalues(matrix):
    require_square(matrix)
    return matrix.eigenvals()


def eigenvectors(matrix):
    require_square(matrix)
    return matrix.eigenvects()


def modal_matrix(matrix):
    """Return P, whose columns are a complete independent eigenvector basis."""
    require_square(matrix)
    columns = [v for _, _, vectors in eigenvectors(matrix) for v in vectors]
    if len(columns) != matrix.cols:
        raise ValueError("The matrix does not have enough independent eigenvectors to form an invertible modal matrix.")
    return sp.Matrix.hstack(*columns)
