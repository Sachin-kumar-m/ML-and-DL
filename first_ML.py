import sys, platform
# import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
import sklearn

from sklearn.datasets import fetch_california_housing

housing = fetch_california_housing(as_frame=True)
df = housing.frame

print("Shpae:",df.shape)
print("Features:",housing.feature_names)
print("Target:",housing.target_names)