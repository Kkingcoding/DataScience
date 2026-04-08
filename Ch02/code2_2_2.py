# 넘파이 배열 <-> 판다스 배열 변환

import pandas as pd
import numpy as np

# 넘파이 1차원 배열을 판다스로 변환
w_np = np.array([65.4, 71.3, np.nan, 57.8]) # 넘파이 1차원 배열
weight = pd.Series(w_np)                    # 넘파이 배열을 판다스 시리즈로
print(weight)                               # 판다스 시리즈

# 판다스 시리지를 넘파이로 변환
w_np2 = pd.Index.to_numpy(weight)           # 판다스 시리지를 넘파이 배열로
print(w_np2)                                       # 넘파이 1차원 배열