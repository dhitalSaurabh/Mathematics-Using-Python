# Python program to find the value of Z+W, Z-W, Z*W, Z/W of the complex numbers Z = 5 + 12i, W = 3 + 4i.
import numpy as np
import matplotlib.pyplot as plt

# Define the complex numbers
z = 5 + 12j
w = 3 + 4j

# Perform operations
sum_result = z + w
diff_result = z - w
prod_result = z * w
div_result = z / w

# Print results
print("z =", z)
print("w =", w)

print("\nz + w =", sum_result)
print("z - w =", diff_result)
print("z * w =", prod_result)
print("z / w =", div_result)

# Plot the complex numbers on Argand plane
plt.figure(figsize=(8, 8))

# Original complex numbers
plt.quiver(0, 0, z.real, z.imag,
           angles='xy', scale_units='xy', scale=1,
           color='blue', label='z = 5 + 12i')

plt.quiver(0, 0, w.real, w.imag,
           angles='xy', scale_units='xy', scale=1,
           color='green', label='w = 3 + 4i')

# Results
plt.quiver(0, 0, sum_result.real, sum_result.imag,
           angles='xy', scale_units='xy', scale=1,
           color='red', label='z + w')

plt.quiver(0, 0, diff_result.real, diff_result.imag,
           angles='xy', scale_units='xy', scale=1,
           color='purple', label='z - w')

# Labels and grid
plt.xlim(-20, 40)
plt.ylim(-20, 40)

plt.axhline(0, color='black')
plt.axvline(0, color='black')

plt.xlabel('Real Axis')
plt.ylabel('Imaginary Axis')
plt.title('Complex Numbers on Argand Plane')

plt.grid(True)
plt.legend()

plt.show()