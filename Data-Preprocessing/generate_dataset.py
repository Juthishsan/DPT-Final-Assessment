import pandas as pd
import numpy as np

# Generate random dataset
np.random.seed(42)
data = {
    'customer_id': np.arange(1, 21),
    'age': np.random.randint(18, 60, 20),
    'income': np.random.randint(20000, 100000, 20).astype(float),
    'purchases': np.random.randint(0, 10, 20),
    'feedback_score': np.random.choice([1, 2, 3, 4, 5, None], 20)
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Add duplicates and missing values intentionally
df.loc[5] = df.loc[2]
df.loc[10, 'income'] = None
df.loc[15, 'age'] = None

# Save dataset
df.to_csv('raw_dataset.csv', index=False)
print("✅ Random dataset generated as 'raw_dataset.csv'")
