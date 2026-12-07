# Python program to plot y = x^3 for x in [-5, 5]
import numpy as np
import matplotlib.pyplot as plt

# Generate x values from -5 to 5
x = np.linspace(-5, 5, 500)

# Compute y = x^3
y = x**3

# Plot the graph
plt.plot(x, y, label='y = x^3', color='red')

# Add labels and title
plt.xlabel('x')
plt.ylabel('y')
plt.title('Plot of y = x^3 for x in [-5, 5]')

# Add grid and legend
plt.grid(True)
plt.legend()

# Show the plot
plt.show()