# Python program to find vector(a)Xvector(b) if vector(a) = (3,4,-6) and vector(b) = (2,4,-3)
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Define the vectors
a = np.array([3, 4, -6])
b = np.array([2, 4, -3])

# Compute the cross product
cross_product = np.cross(a, b)

# Print the result
print("Vector a =", a)
print("Vector b =", b)
print("a × b =", cross_product)

# Create 3D plot
fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot vectors from origin
origin = [0, 0, 0]

ax.quiver(*origin, *a, color='blue', label='Vector a')
ax.quiver(*origin, *b, color='green', label='Vector b')
ax.quiver(*origin, *cross_product, color='red', label='a × b')

# Set axis labels
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')

# Set plot limits
ax.set_xlim([-10, 15])
ax.set_ylim([-10, 15])
ax.set_zlim([-10, 15])

# Add title and legend
ax.set_title('3D Plot of Vectors and Cross Product')
ax.legend()

# Show plot
plt.show()