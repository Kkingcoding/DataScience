# 넘파이 2차원 배열 <-> 판다스 데이터프레임
import pandas as pd
import numpy as np

# 넘파이 2차원 배열을 판다스로 변환
s_np = np.array([[85, 96, 40, 95],
                 [73, 69, 45, 80],
                 [78, 50, 60, 90]]) # 넘파이 2차원 배열
s_np
score2 = pd.DataFrame(s_np)                 # 넘파이 배열을 판다스 데이터프레임으로
print(score2)                               # 판다스 데이터프레임

# 데이터프레임을 넘파이로 2차원 배열로 변환
score_np = score2.to_numpy()                # 데이터프레임을 넘파이 배열로
print(score_np)