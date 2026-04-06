import matplotlib.pyplot as plt

# Example average values from your 3 benchmark runs
labels = ['Small (10)', 'Medium (50)', 'Large (150)']

# Replace these with your real averaged numbers
avg_time = [0.48, 2.45, 42.79]       # seconds
avg_memory = [2.21, 2.4, 2.77]        # MB
assigned = [10, 50, 150]
unassigned = [0, 0, 0]              # adjust if needed

x = range(len(labels))

plt.figure(figsize=(18, 5))

# Time comparison
plt.subplot(1, 3, 1)
plt.bar(labels, avg_time, color='skyblue')
plt.title("Average Execution Time")
plt.ylabel("Time (s)")

# Memory comparison
plt.subplot(1, 3, 2)
plt.bar(labels, avg_memory, color='lightgreen')
plt.title("Average Memory Usage")
plt.ylabel("Peak Memory (MB)")

# Assignment comparison
plt.subplot(1, 3, 3)
plt.bar(x, assigned, label='Assigned', color='orange')
plt.bar(x, unassigned, bottom=assigned, label='Unassigned', color='red')
plt.xticks(x, labels)
plt.title("Assignment Accuracy")
plt.ylabel("Number of Students")
plt.legend()

plt.tight_layout()
plt.savefig("pictures/benchmark_comparison.png")
print("✅ Saved benchmark_comparison.png")
