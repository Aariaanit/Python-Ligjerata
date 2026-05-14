import matplotlib
matplotlib.use("Agg")

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy import constants, io
from scipy.interpolate import UnivariateSpline, interp1d
from scipy.optimize import minimize, root
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import ConvexHull, Delaunay
from scipy.spatial.distance import euclidean
from scipy.stats import kstest, ttest_ind


BASE_DIR = Path(__file__).resolve().parent


def print_section(title):
    print(f"\n{'=' * 20} {title} {'=' * 20}")


def test_intro():
    print_section("1. Hyrje ne SciPy dhe Konstantat")
    print("Versioni i SciPy:", scipy.__version__)
    print("liter =", constants.liter)
    print("kilo =", constants.kilo)
    print("mega =", constants.mega)
    print("nano =", constants.nano)


def test_interpolation():
    print_section("2. Interpolimi")

    xs = np.arange(0, 11)
    ys = 3 * xs + 2

    linear_func = interp1d(xs, ys)
    x_new = np.arange(2.5, 7.0, 0.5)
    y_new = linear_func(x_new)

    print("interp1d x =", x_new)
    print("interp1d y =", y_new)

    ys_spline = xs**2 + np.sin(xs)
    spline_func = UnivariateSpline(xs, ys_spline)
    x_spline = np.arange(1.5, 5.0, 0.5)
    y_spline = spline_func(x_spline)

    print("spline x =", x_spline)
    print("spline y =", y_spline)


def test_sparse():
    print_section("3. Sparse Data")

    arr = np.array([
        [0, 0, 0, 5],
        [0, 8, 0, 0],
        [0, 0, 0, 0],
        [2, 0, 0, 9],
    ])

    sparse_matrix = csr_matrix(arr)
    print("CSR matrix:")
    print(sparse_matrix)
    print("Elemente jo-zero:", sparse_matrix.count_nonzero())


def test_graph():
    print_section("4. Grafi dhe Connected Components")

    graph_arr = np.array([
        [0, 1, 0, 0],
        [1, 0, 0, 0],
        [0, 0, 0, 1],
        [0, 0, 1, 0],
    ])

    graph_sparse = csr_matrix(graph_arr)
    n_components, labels = connected_components(graph_sparse)

    print("Numri i komponenteve:", n_components)
    print("Etiketat e nyjeve:", labels)


def test_distance():
    print_section("5. Distanca Euklidiane")

    p1 = (2, 3)
    p2 = (8, 11)
    distance = euclidean(p1, p2)

    print("Pika 1:", p1)
    print("Pika 2:", p2)
    print("Distanca:", distance)


def test_delaunay():
    print_section("6. Delaunay Triangulation")

    points = np.array([
        [1, 1],
        [2, 4],
        [4, 3],
        [5, 1],
        [3, 0],
        [2, 2],
    ])

    triangulation = Delaunay(points)
    output_file = BASE_DIR / "delaunay_detyrë.png"

    plt.figure(figsize=(6, 4))
    plt.triplot(points[:, 0], points[:, 1], triangulation.simplices, color="blue")
    plt.scatter(points[:, 0], points[:, 1], color="red")
    plt.title("Delaunay Triangulation")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.tight_layout()
    plt.savefig(output_file)
    plt.close()

    print("Triangulimi u ruajt te:", output_file)


def test_convex_hull():
    print_section("7. Convex Hull")

    points = np.array([
        [0, 2],
        [1, 4],
        [3, 4],
        [5, 0],
        [4, 1],
        [2, 2],
        [1, 1],
        [3, 0],
    ])

    hull = ConvexHull(points)
    output_file = BASE_DIR / "convex_hull_detyrë.png"

    plt.figure(figsize=(6, 4))
    plt.scatter(points[:, 0], points[:, 1], color="purple")
    for simplex in hull.simplices:
        plt.plot(points[simplex, 0], points[simplex, 1], "k-")
    plt.title("Convex Hull")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.tight_layout()
    plt.savefig(output_file)
    plt.close()

    print("Convex hull u ruajt te:", output_file)


def test_optimization():
    print_section("8. Root dhe Minimization")

    def f(x):
        return x + np.cos(x)

    def g(x):
        return x**2 + 4 * x + 4

    root_result = root(f, 0)
    min_result = minimize(g, 0, method="BFGS")

    print("Rrenja e f(x) = x + cos(x):", root_result.x)
    print("Minimumi i g(x): x =", min_result.x)
    print("Vlera minimale e funksionit:", min_result.fun)


def test_matlab_array():
    print_section("9. MATLAB Array")

    arr = np.arange(10)
    mat_file = BASE_DIR / "arr.mat"

    try:
        io.savemat(mat_file, {"vec": arr})
        loaded_data = io.loadmat(mat_file, squeeze_me=True)
        print("Array i ruajtur:", arr)
        print("Array i lexuar:", loaded_data["vec"])
    except Exception as exc:
        print("Gabim gjate punes me .mat file:", exc)


def test_significance():
    print_section("10. Statistical Significance")

    np.random.seed(42)
    v1 = np.random.normal(loc=0, scale=1, size=100)
    v2 = np.random.normal(loc=0.5, scale=1, size=100)

    ttest_result = ttest_ind(v1, v2)
    print("T-test statistika:", ttest_result.statistic)
    print("T-test p-value:", ttest_result.pvalue)

    v = np.random.normal(size=100)
    ks_result = kstest(v, "norm")
    print("KS-test statistika:", ks_result.statistic)
    print("KS-test p-value:", ks_result.pvalue)

    if ttest_result.pvalue < 0.05:
        print("Ka dallim statistikisht domethenes sepse p-value < 0.05.")
    else:
        print("Nuk ka dallim statistikisht domethenes sepse p-value >= 0.05.")


def main():
    test_intro()
    test_interpolation()
    test_sparse()
    test_graph()
    test_distance()
    test_delaunay()
    test_convex_hull()
    test_optimization()
    test_matlab_array()
    test_significance()


if __name__ == "__main__":
    main()
