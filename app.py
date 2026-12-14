"""Run with: streamlit run app.py"""

import streamlit as st
import sympy as sp
from sympy.matrices.exceptions import MatrixError
from sympy.polys.polyerrors import PolynomialError

import matrix_operations as mo


st.set_page_config(page_title="Matrix Calculator", page_icon="▦", layout="centered")
st.title("Matrix Calculator")
st.caption("Linear Algebra Operations")

OPERATIONS = (
    "Transpose", "Determinant", "Inverse", "Solve AX = B",
    "Eigenvalues", "Eigenvectors", "Modal Matrix",
)

left, right = st.columns(2)
rows = left.number_input("Rows", min_value=1, max_value=6, value=2, step=1)
cols = right.number_input("Columns", min_value=1, max_value=6, value=2, step=1)
operation = st.selectbox("Operation", OPERATIONS)

st.subheader("Matrix A")
st.caption("Enter integers, decimals or fractions, such as -2, 0.5 or 3/4.")
values = []
for i in range(rows):
    cells = st.columns(cols)
    values.append([
        cell.text_input(
            f"A row {i + 1}, column {j + 1}",
            value="1" if i == j else "0",
            key=f"a_{i}_{j}", label_visibility="collapsed",
        )
        for j, cell in enumerate(cells)
    ])

b_values = None
if operation == "Solve AX = B":
    st.subheader("Vector B")
    b_values = [[st.text_input(f"B row {i + 1}", value="0", key=f"b_{i}")] for i in range(rows)]
elif operation != "Transpose" and rows != cols:
    st.info("This operation requires a square matrix. Set Rows and Columns to the same value.")


def show_result(label, value):
    st.latex(label + " = " + sp.latex(value))


if st.button("Calculate", type="primary", use_container_width=True):
    st.divider()
    st.subheader("Result")
    try:
        matrix = mo.make_matrix(values)
        if operation == "Transpose":
            show_result(r"A^T", mo.transpose(matrix))
        elif operation == "Determinant":
            show_result(r"\det(A)", mo.determinant(matrix))
        elif operation == "Inverse":
            show_result(r"A^{-1}", mo.inverse(matrix))
        elif operation == "Solve AX = B":
            vector = mo.make_matrix(b_values)
            status, solution, parameters = mo.solve_system(matrix, vector)
            if status == "inconsistent":
                st.warning("No solution exists for this system.")
            else:
                if status == "unique":
                    st.success("Unique solution")
                else:
                    st.info("Infinitely many solutions. The parameters are arbitrary.")
                show_result("X", solution)
                if parameters:
                    st.latex(r",\quad".join(sp.latex(p) for p in parameters))
        elif operation == "Eigenvalues":
            for i, (value, multiplicity) in enumerate(mo.eigenvalues(matrix).items(), 1):
                show_result(rf"\lambda_{{{i}}}", value)
                st.caption(f"Algebraic multiplicity: {multiplicity}")
        elif operation == "Eigenvectors":
            for i, (value, multiplicity, vectors) in enumerate(mo.eigenvectors(matrix), 1):
                show_result(rf"\lambda_{{{i}}}", value)
                st.caption(f"Algebraic multiplicity: {multiplicity} | Independent eigenvectors: {len(vectors)}")
                for j, vector in enumerate(vectors, 1):
                    show_result(rf"v_{{{i},{j}}}", vector)
        elif operation == "Modal Matrix":
            show_result("P", mo.modal_matrix(matrix))
            st.caption("The columns of P are linearly independent eigenvectors of A.")
    except ValueError as exc:
        st.warning(str(exc))
    except (NotImplementedError, MatrixError, PolynomialError):
        st.warning("An exact symbolic result could not be computed for this matrix. Try a smaller or simpler matrix.")
