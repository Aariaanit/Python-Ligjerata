import matplotlib
matplotlib.use('Agg')

import numpy as np
from scipy.spatial import Delaunay
import matplotlib.pyplot as plt
from pathlib import Path

# Triangulation

points = np.array([
  [2, 4],
  [1, 4],
  [3, 2],
  [2, 2],
  [5, 1]
])

simplices = Delaunay(points).simplices

plt.triplot(points[:, 0], points[:, 1], simplices, color='b')
plt.scatter(points[:, 0], points[:, 1], color='r')
plt.title("Delaunay Triangulation")
plt.xlabel("X")
plt.ylabel("Y")
plt.tight_layout()

output_file = Path(__file__).with_name("spatialData_output.png")
plt.savefig(output_file)
print(f"Grafiku u ruajt te: {output_file}")