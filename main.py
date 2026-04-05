import matplotlib.pyplot as plt
from dataset import generate_data
from algorithms import bubble_sort, insertion_sort, selection_sort, merge_sort, quick_sort
from benchmark import benchmark_algorithm, save_to_csv


algorithms = {
    "Bubble Sort": bubble_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort
}

sizes = [100, 500, 1000, 2000]

results = {}

# Run benchmarking
for name, func in algorithms.items():
    times = []

    for size in sizes:
        data = generate_data(size)
        avg_time = benchmark_algorithm(func, data, runs=5)
        times.append(avg_time)

    results[name] = times


# Save results (DATA SCIENCE FEEL)
save_to_csv(results, sizes)


# Plot results
plt.figure(figsize=(8, 5))

for name, times in results.items():
    plt.plot(sizes, times, marker='o', label=name)

plt.title("Algorithm Performance Comparison")
plt.xlabel("Input Size")
plt.ylabel("Time (seconds)")
plt.grid(True)
plt.legend()
plt.show()


# 🔥 AI-STYLE INSIGHT SYSTEM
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

    print(f"{name}: {complexity} | Avg growth: {avg_growth:.2f}")

    
    
