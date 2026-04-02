import time

import time

def measure_time(algorithm, data, runs=5):
    total_time = 0

    for _ in range(runs):
        start = time.time()
        algorithm(data.copy())
        end = time.time()
        total_time += (end - start)

    return total_time / runs
