import pandas as pd

df = pd.read_csv(r'C:\Users\AI2-20\Desktop\Code\Ch04\GNI2014.csv')  # csv 파일 읽기

print("앞 5개 행 \n", df.head())

print("\n행 개수: ", df.shape[0]) 
print("열 개수: ", df.shape[1])

print("소속 대륙 종류: ",df.columns)

# Norway 인구수, 국민총생산
print("\n Norway 인구수: ", df.iloc[1, 3:5])

# 유럽에 속한 국가 목록

# 인구수가 5천만 명 이상이 국가 목록

# 유럽 국가들 평균 인구수

# Canada보다 GNI가 많은 나라의 평균 GNI 

# North America 의 인구가 10% 늘었을 때 인구수

# 