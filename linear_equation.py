# Simple Python Program to Solve Linear Equations and Plot the Solution Graph

import numpy as np
import matplotlib.pyplot as plt

# Coefficient matrix
A = np.array([
    [1, 2, -3],
    [3, 4,  2],
    [2, 3,  1]
], dtype=float)

# Constant matrix
B = np.array([14, 17, 11], dtype=float)

# Solve equations
solution = np.linalg.solve(A, B)

x = solution[0]
y = solution[1]
z = solution[2]

# Print solution
print("\nSolution:")
print(f"x = {x:.2f}")
print(f"y = {y:.2f}")
print(f"z = {z:.2f}")

# -----------------------------------
# GRAPH PLOT
# -----------------------------------

variables = ['x', 'y', 'z']
values = [x, y, z]

plt.figure(figsize=(7, 5))

bars = plt.bar(
    variables,
    values,
    color=['blue', 'green', 'red']
)

# Add values on bars
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        f'{height:.2f}',
        ha='center',
        va='bottom',
        fontsize=12
    )

# Graph labels
plt.title("Solution of Linear Equations")
plt.ylabel("Values")
plt.xlabel("Variables")

# Grid
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Save graph
plt.savefig("linear_solution_graph.png")

# Show graph
plt.show()

print("\nGraph saved as 'linear_solution_graph.png'")