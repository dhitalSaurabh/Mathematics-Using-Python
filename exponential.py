# Python program to plot y = e^x for x in [-1, 1]

import numpy as np
import matplotlib.pyplot as plt

# Generate x values
x = np.linspace(-1, 1, 500)

# Function y = e^x
y = np.exp(x)

# Plot graph
plt.figure(figsize=(7, 5))

plt.plot(x, y, color='green', linewidth=2, label=r'$y = e^x$')

# Axes
plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)

# Labels and title
plt.title("Graph of y = e^x (x in [-1, 1])")
plt.xlabel("x")
plt.ylabel("y")

# Grid
plt.grid(True, linestyle='--', alpha=0.6)

# Legend
plt.legend()

# Save image
plt.savefig("exponential_graph.png")

# Show plot
plt.show()

print("Graph saved as 'exponential_graph.png'")