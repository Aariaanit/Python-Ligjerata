from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.poisson(lam=15, size=1000), kde=True)

plt.show()


print("Normal Distribution vs Poisson Distribution")


sns.displot(random.normal(loc=50, scale=7, size=1000), label='normal')
sns.displot(random.poisson(lam=50, size=1000), label='poisson')

plt.show()  