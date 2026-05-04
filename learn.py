import pandas as pd
import numpy as np

df = pd.DataFrame({ 'name': ['Alice', 'Bob', 'Carol', 'Dan'], 'age': [25, 30, 22, 35], 'score': [88, 72, 95, 60], 'city': ['Mumbai', 'Pune', 'Delhi', 'Mumbai'] })
print(df.describe())
