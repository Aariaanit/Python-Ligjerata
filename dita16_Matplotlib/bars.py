# Matplotlib Bars
import matplotlib.pyplot as plt
import numpy as np

# Horizontal
x = np.array(["A", "B", "C", "D"])
y = np.array([30, 40, 10, 20])

plt.barh(x, y)
plt.show()

plt.bar(x, y, color = "red")
plt.show()