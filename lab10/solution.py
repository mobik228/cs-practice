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
    result = np.linalg.norm(np.array(first)-np.array(second))
    return float(result)


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float] :
    result = np.linalg.solve(matrix, vector)
    return result.tolist()

def tensor_channel_mean(tensor: list) -> list:
    tensor = np.asarray(tensor).mean(axis=-1).tolist()
    return tensor


if __name__ == '__main__':
  print(make_table(3, 5))
  print(rectangle([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]], 0, 2, 0, 2))
  print(replace_rectangle([[8, 8, 8, 8, 8], [8, 8, 8, 8, 8]], 0, 2, 0, 2, 1))
  print(matrix_vector_product([[12, 23, 24, 25], [30, 32, 33, 50]], [1, 1, 1, 1]))
  print(transpose_matrix([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]]))
  print(matrix_multiply([[1, 2], [2, 3], [4, 5]], [[12, 13, 14], [15, 16, 17]]))
  print(point_distance([3.5, 4, 3.2], [5, 7, 8]))
  print(solve_system([[2.0, 1.5], [3.6, 2.7]], [3.6, 4]))
  print(tensor_channel_mean([
    [[10, 20, 30], [40, 50, 60]],
    [[70, 80, 90], [100, 110, 120]]
]))
