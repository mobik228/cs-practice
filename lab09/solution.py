import numpy as np


def make_hours() -> list[int]:
    hours = np.arange(0, 22, 3)
    return hours.tolist()

def vector_report(values: list[float]) -> dict:
    dict_vect = {'third': (values[2]), "last": (values[-1]), 'middle': (values[2:6]), 'every_second':
                 values[::2], 'reversed': values[::-1]}
    return dict_vect


def change_vector(values: list[float]) -> list[float]:
    vector = np.asarray(values.copy())
    vector[2:4] = 99
    vector[::2] = -1
    return vector.tolist()

def cap_above(values: list[float], limit: float) -> list[float]:
    cap = np.asarray(values.copy())
    cap[cap > limit] = limit
    return cap.tolist()

def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    temperature = np.asarray(values.copy())
    temperature[:] = temperature * 9 /5 + 32
    return temperature.tolist()





if __name__ == '__main__':
    print(make_hours())
    print(vector_report([0, 3, 6, 9, 12, 15, 18, 21]))
    print(change_vector([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]))
    print(cap_above([1, 1, 1, 1, 1], 0))
    print(celsius_to_fahrenheit([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]))