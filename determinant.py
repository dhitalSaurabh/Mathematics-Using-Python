# Write a program to find inverse, rank and detreminant of a 3X3 matrix using python.
import numpy as np
import matplotlib.pyplot as plt

print("Enter values for a 3x3 matrix:")

matrix = []

for i in range(3):
    row = list(map(float, input(f"Enter row {i+1} values separated by space: ").split()))
    
    while len(row) != 3:
        print("Please enter exactly 3 values.")
        row = list(map(float, input(f"Enter row {i+1} again: ").split()))
    
    matrix.append(row)

A = np.array(matrix)
# MATRIX CALCULATIONS
det = np.linalg.det(A)
rank = np.linalg.matrix_rank(A)

# Check if inverse exists
if det != 0:
    inv = np.linalg.inv(A)
else:
    inv = None

# PRINT RESULTS

print("\nOriginal Matrix A:")
print(A)

print(f"\nDeterminant : {det:.4f}")
print(f"Rank        : {rank}")

if inv is not None:
    print("\nInverse Matrix A⁻¹:")
    print(np.round(inv, 4))

    print("\nVerification A × A⁻¹ (should be Identity):")
    print(np.round(A @ inv, 4))
else:
    print("\nMatrix is singular. Inverse does not exist.")

# GRAPH VISUALIZATION
if inv is not None:

    fig, axes = plt.subplots(1, 3, figsize=(13, 4))

    fig.suptitle(
        f"Matrix Analysis | det = {det:.2f} | rank = {rank}",
        fontsize=13
    )
    titles = [
        "Original Matrix A",
        "Inverse Matrix A",
        "Verification A × A(Inverse)"
    ]

    data = [
        A,
        inv,
        A @ inv
    ]

    cmaps = [
        "Blues",
        "Oranges",
        "Greens"
    ]

    for ax, title, mat, cmap in zip(axes, titles, data, cmaps):

        im = ax.imshow(mat, cmap=cmap)

        ax.set_title(title)

        ax.set_xticks([0, 1, 2])
        ax.set_yticks([0, 1, 2])

        # Add matrix values inside graph
        for i in range(3):
            for j in range(3):
                ax.text(
                    j,
                    i,
                    f"{mat[i, j]:.2f}",
                    ha="center",
                    va="center",
                    fontsize=11,
                    fontweight="bold",
                    color="black"
                )

        plt.colorbar(im, ax=ax)

    plt.tight_layout()

    # Save graph image
    plt.savefig("matrix_analysis.png", dpi=150, bbox_inches="tight")

    print("\nPlot saved as 'matrix_analysis.png'")

    plt.show()