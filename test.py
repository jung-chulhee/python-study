# name, age, grade = "Alice", 14, 2
# print("이름:", name)
# print("나이", age)
# print("학년:", grade)

# *************************************

# # x = 1 
# # y = 2

# # x,y = y,x
# # print(x,y)

# *************************************

# a = 1
# b = 3.14
# c = '안녕'
# d = True

# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))

# *************************************

# # 가능한 경우

# print(int(3.7)) #3(소수점 이하 절삭)
# print(int("10")) # 10
# print(int(True)) # 1
# print(int(False)) # 0

# # 불가능한 경우(에러발생)

# print(int("3.14")) # valueError: invalid literal
# print(int("abc")) # valueError


# *************************************

# cat = '고양이'
# age = 15
# gender = '수컷'
# name = '꽁꽁이'
# skill = '냥냥 펀치'

# print(f'''우리집 {cat}는 나이가 {age}살이고 성별은 {gender}입니다.
# 이름은 {name}이고 주특기는 {skill}입니다''')

# *************************************

# 영화 제목, 상영 상태, 개봉 날짜, 줄거리, 장르, 국가, 평점(실관람객 평점, 네티즌 평점), 순위/누적 관객수
# 줄바꿈 필수, f-string, 실행 후 결과 캡쳐 업로드 / 코드는 캡쳐후 DM 

# title = "avatar Fire and Ash"
# condition = "now showing"
# opening_data = "2025.12.17"
# story = '''Instead of rejecting Pandora, they no longer hate humans! A battle that will shake everyone's fate begins! 
# With the exception of their son, Neteiyam, famous for his war against humans, Jake and Neytiri are plunged into deep sorrow.
# While Varang's leadership seems to lack the necessary wisdom to exist, Pandora faces a greater danger, and the Sulley family is left with a choice...'''
# genre = "SF,action,adventure"
# nation = "USA"
# audience_score = 8.95
# netizen_score = 8.15
# num_of_audience = "1st/417M"

# print(f'''title: {title}
      
# condition: {condition}

# opening data: {opening_data}

# story: {story}

# genre: {genre}

# nation: {nation}

# audience score: {str(audience_score)}

# netizen score: {str(netizen_score)}

# number of audience: {num_of_audience}'''  )

# *************************************

# name = "정철희"
# MBTI = "ISTP"
# hobby = "working out"
# applying_purpose = "생산기술/품질관리 취업을 위한 프로그래밍 언어 학습 및 데이터 활용"
# region = "부산"
# favorite_food = "치킨"
# dislike_food = "징그러운것들"
# favorite_color = "검정색"
# favorite_music_genre = "팝송"
# blood_type = "AB"
# birth_date = "2000.02.01"
# major = "기계자동차공학부"
# dinner_y = "햄버거"
# dinner_t = "볶음밥"
# dinner_to = "치킨"
# socks_color = "검정색"
# cloth_color = "아이보리"
# pants_color = "갈색"
# birth_region = "홍농"
# favorite_coffee = "아아"

# print(f'''제 이름은 {name}이고 MBTI는 {MBTI}입니다.\n취미는 {hobby}이고 지원동기는 {applying_purpose}입니다
# 거주지는 {region}이고 가장좋아하는 음식은 {favorite_food}입니다. 싫어하는 음식은 {dislike_food}입니다.
# 가장 좋아하는 색은 {favorite_color}이고 가장 좋아하는 음악은 {favorite_music_genre}입니다.
# 제 혈액형은 {blood_type}이고 태어난 날짜는 {birth_date}이며 제 전공은 {major}입니다. 
# 어제먹은 음식은 {dinner_y} 오늘먹은 음식은 {dinner_t} 내일 먹을 음식은 {dinner_to}입니다. 
# 지금 내 양말 색깔은 {socks_color}이며, 옷 색깔은 {cloth_color} 바지 색깔은 {pants_color}입니다. 
# 제가 태어난 곳은 {birth_region} 가장 좋아하는 음료는 {favorite_coffee} 입니다.''')

# *************************************

# a = ((300000 - 80000 - 9000*5 + 120000)*1.2 ) * 2/3
# print(int(a))

# # 시작 용돈
# money = 300000
# # 책 구매
# money -= 80000
# #평일 점심값(9천원씩 5일간)
# money -= 9000*5
# #과외 알바 수입
# money += 120000
# #부모님 추가 용돈 (현재 금액의 20%)
# money -= money*0.2
# #전기요금 등으로 1/3 지출
# money -= money/3
# #최종
# print(f"최종 남은 금액: {int(money)}원")

# *************************************



# *************************************
