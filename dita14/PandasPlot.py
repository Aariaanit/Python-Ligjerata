from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

#ploting
df = pd.read_csv(Path(__file__).resolve().parent / 'data.csv')

df.plot()

plt.show()

#Scatter Plot
df.plot(kind = 'scatter', x = 'Duration', y = 'Calories')

plt.show()

df.plot(kind = 'scatter', x = 'Duration', y = 'Maxpulse')

plt.show()

#Hist Plot
df["Duration"].plot(kind = 'hist')

plt.show()