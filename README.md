# Algorithm Performance Comparator

This project explores and compares the real-world performance of sorting algorithms by measuring execution time across varying input sizes and visualizing their growth patterns.

---

## 🚀 Overview

Understanding algorithm efficiency is fundamental in computer science. While time complexity is often taught theoretically, this project demonstrates how different algorithms behave in practice.

The system benchmarks multiple sorting algorithms and visualizes their scalability using graphical analysis.

---

## ⚙️ Features

- Implementation of:
  - Bubble Sort (O(n²))
  - Insertion Sort (O(n²))
  - Selection Sort (O(n²))
  - Merge Sort (O(n log n))
  - Quick Sort (O(n log n))
- Performance benchmarking using averaged execution time
- Comparison across multiple dataset sizes
- Visualization of algorithm growth trends using matplotlib

---

## 🧪 Methodology

- Random datasets are generated for different input sizes
- Each algorithm is executed multiple times per dataset
- Average execution time is computed for accuracy
- Results are plotted to show scalability and performance differences

---

## 📊 Key Insight

The results clearly demonstrate that:

- O(n²) algorithms scale poorly as input size increases
- O(n log n) algorithms remain efficient and scalable

This highlights the practical importance of choosing efficient algorithms in real-world applications.

---

## 🛠️ Technologies Used

- Python
- Matplotlib

---

## ▶️ How to Run

1. Install dependencies:

```
pip install -r requirements.txt
```

2. Run the program:

```
python main.py
```




## 📊 Example Output

The program generates a line graph showing how each algorithm performs as input size increases. This makes it easy to visually compare the scalability and efficiency of different algorithms.

---

## 👤 Author

Matthew Obayemi
