import time
import csv

def measure_time(func, data):
    start = time.perf_counter()
    func(data.copy())
    end = time.perf_counter()
    return end - start


def benchmark_algorithm(func, data, runs=5):
    times = []

    for _ in range(runs):
        t = measure_time(func, data)
        times.append(t)

    avg_time = sum(times) / len(times)
    return avg_time


def save_to_csv(results, sizes, filename="results.csv"):
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Algorithm", "Input Size", "Time"])

        for name, times in results.items():
            for size, time_taken in zip(sizes, times):
                writer.writerow([name, size, time_taken])

                