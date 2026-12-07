import numpy as np
import matplotlib.pyplot as plt

# Generate x values from -pi to pi
x = np.linspace(-np.pi, np.pi, 500)

# Compute y = cos(x)
y = np.cos(x)

# Plot the graph
plt.plot(x, y, label='y = cos(x)', color='blue')

# Add labels and title
plt.xlabel('x')
plt.ylabel('cos(x)')
plt.title('Plot of y = cos(x) for x in [-π, π]')

# Add grid and legend
plt.grid(True)
plt.legend()

# Show the plot
plt.show()