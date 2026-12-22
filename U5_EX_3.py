import numpy as np
data = np.array([10,20,30,40,50],dtype=float)
minimum, maximum = data.min(), data.max()
scaled = (data-minimum)/(maximum-minimum)
print("Original:",data)
print("Min-Max scaled:",scaled)
# Standardization (z-score) for comparison.
standardized = (data-data.mean())/data.std()
print("Standardized:",standardized)
