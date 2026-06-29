# Matplotlib Bars
import matplotlib.pyplot as plt
import numpy as np

# Horizontal
x = np.array(["A", "B", "C", "D"])
y = np.array([61, 20, 10, 9])

plt.barh(x, y)
plt.show()

plt.bar(x, y, color = "red")
plt.show()