# coding: utf-8
import numpy as np
import matplotlib.pyplot as plt

# Generate data
x = np.arange(-2, 6, 0.1)  # Generate data from -2 to 2 with step 0.1
y = (x -2) ** 3  # Cubic function: y = x³

# Plot graph
plt.plot(x, y, label="$y = (x-2)^3$")
plt.xlabel("x")  # x-axis label
plt.ylabel("y")  # y-axis label
plt.title('Cubic Function')
plt.axhline(y=0, color='k', linewidth=0.5)  # Add horizontal axis line
plt.axvline(x=0, color='k', linewidth=0.5)  # Add vertical axis line
plt.grid(True, linestyle='--', alpha=0.7)  # Add grid
plt.legend()
plt.show()
