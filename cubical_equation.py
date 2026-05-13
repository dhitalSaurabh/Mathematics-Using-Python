# Python program to solve and plot x^3 - 7x^2 + 36 = 0

import numpy as np
import matplotlib.pyplot as plt

coefficients = [1, -7, 0, 36]

# Find roots
roots = np.roots(coefficients)

# Print roots
print("Roots of the equation:")
for i, root in enumerate(roots, start=1):
    print(f"Root {i} = {root}")

# Generate x values
x = np.linspace(-5, 10, 500)

# Equation
y = x**3 - 7*x**2 + 36

# Plot graph
plt.figure(figsize=(8, 5))

plt.plot(x, y, label=r'$x^3 - 7x^2 + 36$', color='blue')

# Plot x-axis and y-axis
plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)

# Plot roots
real_roots = roots[np.isreal(roots)].real

plt.scatter(
    real_roots,
    np.zeros_like(real_roots),
    color='red',
    s=80,
    label='Roots'
)

# Label roots
for root in real_roots:
    plt.text(root, 2, f'{root:.2f}', ha='center', color='red')

# Labels and title
plt.title("Graph of x³ - 7x² + 36 = 0")
plt.xlabel("x")
plt.ylabel("y")

plt.grid(True, linestyle='--', alpha=0.5)

plt.legend()

# Save graph
plt.savefig("cubic_equation_graph.png")

# Show graph
plt.show()

print("\nGraph saved as 'cubic_equation_graph.png'")