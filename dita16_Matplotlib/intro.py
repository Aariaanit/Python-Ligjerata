# Matplotlib is a low level graph plotting library in python that serves as a visualization utility.

# pip install matplotlib
import matplotlib

print(matplotlib.__version__)


# Matplotlib Pyplot
import matplotlib.pyplot as plt
import numpy as np

xpoints = np.array([0, 6])
ypoints = np.array([0, 250])

plt.plot(xpoints, ypoints)
plt.show()


# Matplotlib Plotting
xpoints = np.array([1, 8])
ypoints = np.array([3, 10])

plt.plot(xpoints, ypoints)
plt.show()