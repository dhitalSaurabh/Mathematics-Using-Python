# Python program to plot the function
# y = 6 - 6x^2 + x^4
# for x in [-6, 6]

import numpy as np
import matplotlib.pyplot as plt

# Generate x values from -6 to 6
x = np.linspace(-6, 6, 1000)

# Define the function
y = 6 - 6*(x**2) + (x**4)

# Create the graph
plt.figure(figsize=(8, 5))

# Plot the function
plt.plot(
    x,
    y,
    color='blue',
    linewidth=2,
    label=r'$y = 6 - 6x^2 + x^4$'
)

# Draw x-axis and y-axis
plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)

# Labels and title
plt.title("Graph of y = 6 - 6x² + x⁴")
plt.xlabel("x")
plt.ylabel("y")

# Grid
plt.grid(True, linestyle='--', alpha=0.6)

# Legend
plt.legend()

# Save graph
plt.savefig("function_graph.png")

# Show graph
plt.show()

print("Graph saved as 'function_graph.png'")