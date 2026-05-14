import matplotlib.pyplot as plt
import numpy as np

y = np.array([35, 25, 25, 15])
mylabels = ["Python", "Java", "PHP", "JavaScript"]


plt.pie(y, labels = mylabels)
plt.show() 

# Explode
y = np.array([35, 25, 25, 15])
mylabels = ["Python", "Java", "PHP", "JavaScript"]
myexplode = [0.2, 0, 0, 0]
plt.pie(y, labels = mylabels, explode = myexplode)
plt.show() 

#Shadow
y = np.array([35, 25, 25, 15])
mylabels = ["Python", "Java", "PHP", "JavaScript"]
myexplode = [0.2, 0, 0, 0]

plt.pie(y, labels = mylabels, explode = myexplode, shadow = True)
plt.show() 

#Legend
y = np.array([35, 25, 25, 15])
mylabels = ["Python", "Java", "PHP", "JavaScript"]

plt.pie(y, labels = mylabels)
plt.legend(title = 'Programming languages')
plt.show() 