import pandas as pd
import numpy as np

df = pd.read_csv("data/history.csv")

# Convert date → datetime
df['datetime'] = pd.to_datetime(df['date'])

# 🔥 Add fake hourly variation (since your data has no time)
df = df.loc[df.index.repeat(24)].reset_index(drop=True)
df['hour'] = list(range(24)) * (len(df) // 24)

df['datetime'] = df['datetime'] + pd.to_timedelta(df['hour'], unit='h')

# 🔥 Add temperature (you DON'T have it → simulate it)
np.random.seed(42)
df['temperature'] = np.random.normal(loc=30, scale=5, size=len(df))

# Save cleaned dataset
df[['datetime', 'temperature', 'energy']].to_csv("data/your_dataset.csv", index=False)

print("✅ Dataset fixed and saved as data/your_dataset.csv")