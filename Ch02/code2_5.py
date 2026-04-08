# 숫자 레이블의 부여
# 레이블은 일반적으로 문자열로 지정, 연도와 같은 숫자 지정도 가능
# whatever 레이블이 숫자열 or 문자열, 레이블 값으로 인덱싱 시 반드시 .loc[]메서드 사용

import pandas as pd

population = pd.Series([523, 675, 690, 720, 800])
population.index = [10, 20, 30, 40, 50]  # 숫자 레이블 지정

print(population)           # 전체 출력
print(population.iloc[1])   # 위치 기반
# population.iloc[20]  # 에러 발생
print(population.loc[20])   # 레이블 기반
