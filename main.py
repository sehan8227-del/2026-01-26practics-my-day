contents = [
    {
        "title": "DeathNote",
        "category": "cartoon",
        "format": "comics",
        "memo": "Humanity Chaos Fall"
    },
    {
        "title": "센과 치히로",
        "category": "Animaition",
        "format": "movie",
        "memo": "이름 및 명칭의 중요성"
    },
    {
        "title": "강철의 연금술사",
        "category": "만화",
        "format": "코믹스",
        "memo": "인간에 의한 인간 찬사"
    },
    {
        "title": "헬싱",
        "category": "만화",
        "format": "코믹스",
        "memo": "전쟁의 광기"
    },
    {
        "title": "눈먼자들의 도시",
        "category": "소설",
        "format": "book",
        "memo": "인간의 무력함"
    },
    {
        "title": "악의",
        "category": "소설",
        "format": "book",
        "memo": "종잡을 수 없을 인간의 악의"
    },
    {
        "title": "용의자X의 헌신",
        "category": "소설",
        "format": "book",
        "memo": "사랑의 빠지면 어디까지 추악해질 수 있는가"
    },
    {
        "title": "가면산장_살인사건",
        "category": "소설",
        "format": "book",
        "memo": "사회적인 직위를 위한 합리화"
    }
]
# 콘텐츠 소비 기록을 저장하기 위해 contents라는 리스트를 만들고,각 콘텐츠 정보를 딕셔너리 형태로 저장하였습니다.

#  목록 출력
for idx, c in enumerate(contents, start=1):
    print(idx, c["title"])
# 목록 출력 부분에서 리스트의 순서 번호와 요소를 함께 얻기 위해 enumerate명령어를 써주었고,사용자에게 선택 가능한 목록을 보여주기 위해 title만 출력하였습니다.

#  입력
choice = input("보고 싶은 제목을 입력하세요: ")
#입력 부분을 통하여 사용자가 제목을 선택하고자 하였으며,

#  검색 함수
def get_content(choice):
    for c in contents:
        if c["title"] == choice:
            return c
    return None
# 사용자가 제목을 선택하고 내용을 내놓기 위함으로 값을 내기위해 검색함수를 썼습니다.

# 함수 사용
result = get_content(choice)
# 이 함수는 데이터를 직접 출력하지 않고,코드의 내용을 줄이며,각 코드의 속성에 맞게 혼란이 오는것을 방지 위함으로 함수로 지정 해 주었습니다.

# 결과 처리
if result:
    print("제목:", result["title"])
    print("종류:", result["category"])
else:
    print("해당 작품이 없습니다.")
# 함수로 지정하여 결과처리 부분으로 사용하였고,만약 찾는 결과가 맞다면 제목의 "title"과 종류의 "category" 부분을 사용자가 볼수있도록 출력하여 주고 그것이 아니라면 "해당 작품이 없습니다."라는 문자열을 출력하토록 하였습니다.

