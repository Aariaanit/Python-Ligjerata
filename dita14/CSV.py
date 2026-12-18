from pathlib import Path
import pandas as pd

df = pd.read_csv(Path(__file__).resolve().parent / 'data.csv')

print(df)

print(pd.options.display.max_rows)