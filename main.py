import matplotlib.pyplot as plt
from dataset import generate_data
from algorithms import bubble_sort, insertion_sort, selection_sort, merge_sort, quick_sort
from benchmark import measure_time


def run():
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Insertion Sort": insertion_sort,
        "Selection Sort": selection_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort
    }

    sizes = [100, 500, 1000, 2000]

    plt.figure(figsize=(8, 5))

    for name, func in algorithms.items():
        times = []

        for size in sizes:
            data = generate_data(size)
            time_taken = measure_time(func, data)
            times.append(time_taken)

        plt.plot(sizes, times, marker='o', label=name)

    plt.title("Algorithm Performance Comparison")
    plt.xlabel("Input Size")
    plt.ylabel("Time (seconds)")
    plt.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    run()
    
# Growth analysis (AI-style insight)
print("\nGrowth Analysis:")

for name, times in results.items():
    growth_rates = []

    for i in range(1, len(times)):
        if times[i-1] > 0:
            growth = times[i] / times[i-1]
            growth_rates.append(growth)

    avg_growth = sum(growth_rates) / len(growth_rates)

    if avg_growth > 3:
        complexity = "O(n²) behaviour (quadratic growth)"
    elif avg_growth > 1.5:
        complexity = "O(n log n) behaviour"
    else:
        complexity = "Near linear behaviour"

    print(f"{name}: {complexity}")

    
