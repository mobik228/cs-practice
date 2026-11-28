import numpy as np
def make_table(rows: int, columns: int) -> list[list[int]]:
    matr = np.arange(columns*rows).reshape(rows, columns)
    return matr.tolist()

def rectangle(matrix: list[list[float]],
              row_start: int, row_stop: int, column_start: int, column_stop:int) -> list[list[float]]:
    rectangle_matr = np.array(matrix)[row_start:row_stop, column_start:column_stop]
    return rectangle_matr.tolist()

def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int, value: float) -> list[list[float]]:
    new_matrix = np.array(matrix.copy())
    new_matrix[row_start:row_stop, column_start:column_stop] = value
    return new_matrix.tolist()

def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    matrix = np.array(matrix) @ np.array(vector)
    return matrix.tolist()

def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    result = np.array(left) @ np.array(right)
    return result.tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    return np.array(matrix).T.tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    result = np.linalg.solve(first, second)
    return float(result)


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float] :
    result = np.linalg.solve(matrix, vector)
    return result.tolist()

def tensor_channel_mean(tensor: list) -> list:
    tensor = np.asarray(tensor).mean(axis=-1).tolist()
    return tensor


if __name__ == '__main__':
    print(make_hours())
    print(vector_report([0, 3, 6, 9, 12, 15, 18, 21]))
    print(change_vector([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]))
    print(cap_above([1, 1, 1, 1, 1], 0))
    print(celsius_to_fahrenheit([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))