from pathlib import Path
import pandas as pd

df = pd.read_csv(Path(__file__).resolve().parent / 'data.csv')

print(df.head())

print(df.tail())

print(df.info()) 