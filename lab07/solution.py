gitimport numpy as np


def reshape_rows(values: list[float | int], width: int) -> list[list[float | int]]:
    total = len(values)
    if width <= 0 or total % width:
        return []
    rows_count = total // width
    arr = np.array(values, dtype=float).reshape((rows_count, width))
    return arr.tolist()


def block(matrix: list[list[float]], rows: list[int], columns: list[int]) -> list[list[float]]:
    if not matrix or not rows:
        return []
    if not columns:
        return [[] for _ in range(len(rows))]
    mat = np.array(matrix, dtype=float)
    sub_mat = mat[rows][:, columns]
    return sub_mat.tolist()


def column_means(matrix: list[list[float]]) -> list[float]:
    if not matrix or not matrix[0]:
        return []
    mat = np.array(matrix, dtype=float)
    means = np.mean(mat, axis=0)
    return np.around(means, decimals=6).tolist()


def column_range(matrix: list[list[float]], column: int) -> float:
    if not matrix or not matrix[0]:
        return 0.0
    mat = np.array(matrix, dtype=float)
    col_data = mat[:, column]
    spread = np.ptp(col_data)
    return round(float(spread), 6)

