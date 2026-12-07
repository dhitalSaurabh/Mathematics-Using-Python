# Python program to plot a circle x^2 + y^2 = 25
import numpy as np
import matplotlib.pyplot as plt

# Generate values of theta from 0 to 2π
theta = np.linspace(0, 2 * np.pi, 500)

# Radius of the circle
r = 5

# Parametric equations of the circle
x = r * np.cos(theta)
y = r * np.sin(theta)

# Plot the circle
plt.plot(x, y, label='x² + y² = 25', color='green')

# Make the plot look like a circle
plt.axis('equal')

# Add labels and title
plt.xlabel('x')
plt.ylabel('y')
plt.title('Circle: x² + y² = 25')

# Add grid and legend
plt.grid(True)
plt.legend()

# Show the plot
plt.show()