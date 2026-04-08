import pandas as pd
import numpy as np

# 1. 판다스 시리즈에 저장, 팀 이름을 인덱스로 설정
sales = pd.Series([781, 650, 705, 406, 580, 450, 550, 640],
            index=['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'])
print(sales)

# 2. sales의 배열 길이 출력
print(len(sales))
print(sales.size)

# 3. 인덱스 기준 두 번째 팀 매출액 출력
print(sales.iloc[1])

# 4. F팀의 매출액 출력
print(sales.loc['F'])

# 5. 인덱스 세 번째 : 다섯 번째 팀 매출액 출력
print(sales.iloc[3:6].values)  

# 6. A,B,D팀의 매출액 출력
print(sales.loc[['A','B','D']].values)

# 7. 매출액 500미만 또는 700초과 팀 이름, 매출액 출력
print(sales.loc[(sales < 500) | ( sales > 700 )])

# 8. B팀보다 매출액이 많은 팀 이름, 매출액
teamB = sales.loc['B']
print(sales.loc[sales > teamB])

# 9. 매출액 600 미만 팀 이름
print(sales.loc[sales < 600].index.values)

# 10. 매출액 600미만 팀 매출액 20% 증가시켜 출력
print((sales.loc[sales < 600] * 1.2).values)

# 11. 8개팀 매출액 평균, 합계, 표준편차 출력
print(sales.sum())   # 값들의 합계
print(sales.mean())  # 값들의 평균
print(sales.std())   # 값들의 표준편차

# 12. A,C팀의 매출액을 810,820으로 변경 후 변경 여부 확인
sales.loc['A'] = 810  # 인덱스 'A'의 값을 변경
sales.loc['C'] = 820  # 인덱스 'C'의 값을 변경
print(sales)

# 13. 신생팀 J팀의 매출액 400을 sales에 추가
