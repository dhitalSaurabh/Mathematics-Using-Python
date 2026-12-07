11. # Python program to find a ⃗⋅(b ⃗×c ⃗) and a ⃗×(b ⃗×c ⃗) if a ⃗= (2,-3,7) and b ⃗ = (0,2,-3) and c ⃗= (3,0,8)
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Define the vectors
a = np.array([2, -3, 7])
b = np.array([0, 2, -3])
c = np.array([3, 0, 8])

# Compute b × c
b_cross_c = np.cross(b, c)

# Compute scalar triple product
scalar_triple_product = np.dot(a, b_cross_c)

# Compute vector triple product
vector_triple_product = np.cross(a, b_cross_c)

# Print results
print("Vector a =", a)
print("Vector b =", b)
print("Vector c =", c)

print("\nb × c =", b_cross_c)
print("a · (b × c) =", scalar_triple_product)
print("a × (b × c) =", vector_triple_product)

# Create 3D figure
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Origin point
origin = [0, 0, 0]

# Plot vectors
ax.quiver(*origin, *a, color='blue', label='Vector a')
ax.quiver(*origin, *b, color='green', label='Vector b')
ax.quiver(*origin, *c, color='orange', label='Vector c')

# Plot b × c
ax.quiver(*origin, *b_cross_c, color='purple', label='b × c')

# Plot a × (b × c)
ax.quiver(*origin, *vector_triple_product,
          color='red', label='a × (b × c)')

# Axis labels
ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')

# Set plot limits
ax.set_xlim([-200, 50])
ax.set_ylim([-50, 50])
ax.set_zlim([-50, 80])

# Title and legend
ax.set_title('3D Plot of Vector Triple Products')
ax.legend()

# Show plot
plt.show()