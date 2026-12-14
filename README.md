# Matrix Calculator

Matrix Calculator is an educational web application designed to simplify matrix computations and fundamental linear algebra operations through a clean and user-friendly interface.

The application supports matrix transposition, determinant calculation, matrix inversion, solving systems of linear equations (AX = B), and computing eigenvalues, eigenvectors, and modal matrices.

Developed with AI-assisted programming using **Python, Streamlit, and SymPy**, the project provides accurate mathematical results and an accessible tool for students studying linear algebra.

## Run locally

Install Python 3.10 or later, then open a terminal in this folder:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL shown in the terminal (normally `http://localhost:8501`).

## Operations

Choose a matrix size (1–6 rows and columns), select an operation, enter values and click **Calculate**. Inputs can be integers, decimals or fractions. Results are exact when supported by SymPy.

- Transpose (including rectangular matrices)
- Determinant (square matrices)
- Inverse (invertible square matrices)
- Solve AX = B (unique, infinite or no solution; rectangular systems are supported)
- Eigenvalues (with algebraic multiplicities)
- Eigenvectors (independent basis vectors for each eigenvalue)
- Modal Matrix (an invertible matrix P of eigenvectors, when A is diagonalizable over the complex numbers)

Some larger matrices can produce long symbolic expressions, take longer to compute, or exceed SymPy's exact eigenvector capabilities. The modal matrix is not unique.

## Example

Enter A with rows `4, 1` and `2, 3`. For AX = B, enter B with entries `5, 5`.

| Operation | Expected result |
|---|---|
| Transpose | [[4, 2], [1, 3]] |
| Determinant | 10 |
| Inverse | [[3/10, -1/10], [-1/5, 2/5]] |
| Solve AX = B | X = [1, 1] (column) |
| Eigenvalues | 2, 5 |
| Eigenvectors | [-1/2, 1] for 2; [1, 1] for 5 (or equivalent nonzero multiples) |
| Modal Matrix | [[-1/2, 1], [1, 1]] (column order/scaling may vary) |

Try a singular matrix such as `[[1,2],[2,4]]` for Inverse, or `[[1,1],[0,1]]` for Modal Matrix to see the corresponding validation message.