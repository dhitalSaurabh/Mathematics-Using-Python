
import numpy as np
import matplotlib.pyplot as plt

# Generate values of theta from 0 to 2π
theta = np.linspace(0, 2 * np.pi, 500)

# Semi-major and semi-minor axes
a = 5   # sqrt(25)
b = 3   # sqrt(9)

# Parametric equations of the ellipse
x = a * np.cos(theta)
y = b * np.sin(theta)

# Plot the ellipse
plt.plot(x, y, label='x²/25 + y²/9 = 1', color='purple')

# Make axes scale equally
plt.axis('equal')

# Add labels and title
plt.xlabel('x')
plt.ylabel('y')
plt.title('Ellipse: x²/25 + y²/9 = 1')

# Add grid and legend
plt.grid(True)
plt.legend()

# Show the plot
plt.show()