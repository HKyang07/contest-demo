import numpy as np
import pandas as pd
import tensorflow

s = pd.Series(np.arange(4), index=list('abcd'))
df = pd.DataFrame(np.random.randn(5,3), columns=list('ABC'))
na = np.arange(24).reshape(2,3,4)
# loc inclusive, iloc = python in+exclusive
print(na)
print(df)
print(tensorflow.__version__)