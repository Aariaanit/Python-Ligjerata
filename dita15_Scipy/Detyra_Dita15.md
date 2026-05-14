# Detyra - Dita 15 (SciPy)

## Qellimi
Te praktikohen modulet kryesore te `SciPy` qe jane perdorur ne skedaret e dites 15:
`intro.py`, `interpolation.py`, `sparseData.py`, `Graph.py`, `spatialData.py`,
`convexHull.py`, `Optimizers.py`, `matlabArray.py`, dhe `significance.py`.

## Udhezime
1. Krijo nje skedar te ri me emrin `zgjidhja_dita15.py`.
2. Ne kete skedar zgjidh pikat me poshte.
3. Perdore `numpy`, `scipy` dhe `matplotlib` aty ku duhet.
4. Komento shkurt cdo pjese te kodit qe te kuptohet qarte cfare ben.

## Detyra

### 1. Hyrje ne SciPy dhe konstantat
- Importo `scipy` dhe shfaq versionin e bibliotekes.
- Shfaq vleren e `liter`, `kilo`, `mega` dhe `nano` nga `scipy.constants`.
- Shkruaj me nje koment cfare perfaqeson secila prej tyre.

### 2. Interpolimi
- Krijo dy vargje:
  `xs = np.arange(0, 11)` dhe `ys = 3 * xs + 2`.
- Përdor `interp1d` per te gjetur vlerat e funksionit ne intervalin `2.5` deri `6.5` me hap `0.5`.
- Afisho rezultatin.
- Pastaj krijo nje shembull te dyte me `UnivariateSpline`, ku:
  `ys = xs**2 + np.sin(xs)`.
- Afisho vlerat e interpoluara per `x` nga `1.5` deri `4.5`.

### 3. Sparse Data
- Krijo nje array me shume zero dhe pak vlera jo-zero.
- Ktheje ne `csr_matrix`.
- Printo matricen sparse.
- Shkruaj sa elemente jo-zero ka matrica duke perdorur `.count_nonzero()`.

### 4. Grafi dhe connected components
- Krijo nje matrice lidhjesh `3x3` ose `4x4`.
- Ktheje ne `csr_matrix`.
- Përdor `connected_components` per te gjetur:
  numrin e komponenteve dhe etiketat e nyjeve.
- Shpjego me nje koment cfare do te thote rezultati.

### 5. Distanca Euklidiane
- Zgjidh dy pika ne plan, per shembull `(2, 3)` dhe `(8, 11)`.
- Gjej distancen mes tyre me `euclidean`.
- Afisho rezultatin.

### 6. Delaunay Triangulation
- Krijo te pakten 5 pika 2D me `numpy`.
- Përdor `Delaunay` per te gjetur triangulimin.
- Vizato pikat dhe trekendeshat me `matplotlib`.
- Ruaje grafikun si `delaunay_detyrë.png`.

### 7. Convex Hull
- Përdor nje grup pikash 2D.
- Gjej `ConvexHull`.
- Vizato pikat dhe skajet e hull-it.
- Ruaje figuren si `convex_hull_detyrë.png`.

### 8. Root dhe Minimization
- Shkruaj nje funksion:
  `f(x) = x + cos(x)`
- Gjej rrënjën e tij me `root`.
- Pastaj shkruaj nje funksion tjeter:
  `g(x) = x**2 + 4*x + 4`
- Gjej minimumin me `minimize`.
- Afisho vleren e `x` dhe te funksionit minimal.

### 9. MATLAB Array
- Krijo nje array me 10 numra.
- Ruaje ne nje file `.mat` me `savemat`.
- Lezoje perseri me `loadmat`.
- Afisho vlerat e lexuara.

### 10. Statistical Significance
- Krijo dy sample me `np.random.normal`.
- Përdor `ttest_ind` dhe afisho:
  statistiken dhe `p-value`.
- Krijo nje sample te vetem dhe testo me `kstest` nese ndjek shperndarjen normale.
- Shkruaj me nje koment:
  kur themi qe ka dallim statistikisht domethenes?

## Bonus
- Bashkoji te gjitha rezultatet ne menyre te rregullt me `print()` te qarta.
- Perdore `try/except` te pakten ne nje pjese te kodit.
- Shto nje menu te vogel me funksione, p.sh.:
  `test_interpolation()`, `test_sparse()`, `test_optimization()`.

## Kerkesa minimale
- Kodi duhet te ekzekutohet pa gabime.
- Duhet te kete afishime te qarta per cdo pjese.
- Duhet te ruhen te pakten 2 figura ne disk.

## Pyetje teorike
1. Cili eshte dallimi mes `interp1d` dhe `UnivariateSpline`?
2. Pse perdoren `sparse matrices`?
3. Cfare ben `connected_components`?
4. Cili eshte dallimi mes `root()` dhe `minimize()`?
5. Cfare tregon `p-value` ne nje test statistikor?

## Dorëzimi
- Skedari kryesor: `zgjidhja_dita15.py`
- Figurat:
  `delaunay_detyrë.png`
  `convex_hull_detyrë.png`
- Nese deshiron, mund te shtosh edhe nje skedar `README` me shpjegim te shkurter.
