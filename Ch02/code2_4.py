# 중복 레이블 부여
# 절대 위치 인덱스는 중복되지 않으며 시스템에 의해 자동 관리
# 레이블 인덱스는 사용자가 임의로 지정 가능, 중복 존재 가능

import pandas as pd

age = pd.Series([25, 34, 19, 45, 60])
age.index = ['John', 'Jane', 'Tom', 'Micle', 'Tom']
print(age)

print(age.iloc[3])      # 위치 기반 → 45
print(age.loc['Tom'])   # 레이블 기반 → 2개 출력
