import wikipediaapi
import requests
from bs4 import BeautifulSoup
import re
import pandas as pd

# Wikipedia API 설정
wiki = wikipediaapi.Wikipedia(
    language='ko',
    extract_format=wikipediaapi.ExtractFormat.WIKI,
    user_agent="Your_User_Agent_String_Here"
)

# 데이터프레임 초기화
columns = ['city', 'population', 'extent', 'GDP', 'mascot', 'tree', 'flower', 'bird']

# 주요 도시 및 하위 도시 리스트
main_cities= ["서울특별시", "부산광역시", "대구광역시", "인천광역시", "광주광역시", "대전광역시", "울산광역시", "세종특별자치시", "경기도", "강원특별자치도", "충청북도", "충청남도", "전라북도", "전라남도", "경상북도", "경상남도", "제주특별자치도"]
Gyeonggi_sub_cities=["가평군","고양시","과천시","광명시","광주시_(경기도)","구리시","군포시","김포시","남양주시","동두천시","부천시","성남시","수원시","시흥시","안산시","안성시","안양시","양주시","양평군","여주시","오산시","용인시","의왕시","의정부시","이천시","파주시","평택시","포천시","하남시","화성시"]
Seoul_sub_cities=["강남구","강동구","강북구","강서구_(서울특별시)","관악구","광진구","구로구","금천구","노원구","도봉구","동대문구","동작구","마포구","서대문구","서초구","성동구","성북구","송파구","양천구","영등포구","용산구","은평구","종로구","중구_(서울특별시)","중랑구"]
Gangwon_sub_cities=["강릉시","고성군","동해시","삼척시","속초시","양구군","양양군","영월군","원주시","인제군","정선군","철원군","춘천시","태백시","평창군","홍천군","화천군","횡성군"]
Incheon_sub_cities=["강화군","계양구","남동구","동구_(인천광역시)","미추홀구","부평구","서구_(인천광역시)","연수구"]
Chungbuk_sub_cities=["청주시","충주시","제천시","보은군","옥천군","영동군","증평군","진천군","괴산군","음성군","단양군"]
Chungnam_sub_cities=["천안시", "공주시", "보령시", "아산시", "서산시", "논산시", "계룡시", "당진시", "금산군", "부여군", "서천군", "청양군", " 홍성군", "예산군", "태안군"]
Jeobuk_sub_cities=["전주시","군산시","익산시","정읍시","남원시","김제시","완주군","진안군","무주군","장수군","임실군","순창군","고창군 ","부안군"]
Jeonam_sub_cities=["목포시","여수시","순천시_(전라남도)","나주시","광양시","담양군","곡성군","구례군","고흥군","보성군","화순군","장흥군","강진군 ","해남군","영암군","무안군","함평군","영광군_(전라남도)","장성군","완도군","진도군","신안군"]
Gyeongbuk_sub_cities=["경산시","경주시","고령군","구미시","군위군","김천시","문경시","봉화군","상주시","성주군","안동시","영덕군","영양군 ","영주시","영천시","예천군","울릉군","울진군","의성군","청도군","청송군","칠곡군","포항시"]
Gyeongnam_sub_cities=["거제시","거창군","고성군","김해시","남해군","밀양시","사천시","산청군","양산시","의령군","진주시","창녕군","창원시 ","통영시","하동군","함안군","함양군","합천군"]
Busan_sub_cities=["강서구_(부산광역시)","금정구","기장군","남구_(부산광역시)","동구_(부산광역시)","동래구","부산진구","북구_(부산광역시)","사상구","사하구","서구_(부산광역시)","수영구","연제구 ","영도구","중구_(부산광역시)","해운대구"]
Jeju_sub_cities=["서귀포시","제주시"]

city_groups = {
    "main_cities": ["서울특별시", "부산광역시", "대구광역시", "인천광역시", "광주광역시", "대전광역시", "울산광역시", "세종특별자치시", "경기도", "강원특별자치도", "충청북도", "충청남도", "전라북도", "전라남도", "경상북도", "경상남도", "제주특별자치도"],
    "Gyeonggi_sub_cities": Gyeonggi_sub_cities,
    "Seoul_sub_cities": Seoul_sub_cities,
    "Gangwon_sub_cities": Gangwon_sub_cities,
    "Incheon_sub_cities": Incheon_sub_cities,
    "Chungbuk_sub_cities": Chungbuk_sub_cities,
    "Chungnam_sub_cities": Chungnam_sub_cities,
    "Jeobuk_sub_cities": Jeobuk_sub_cities,
    "Jeonam_sub_cities": Jeonam_sub_cities,
    "Gyeongbuk_sub_cities": Gyeongbuk_sub_cities,
    "Gyeongnam_sub_cities": Gyeongnam_sub_cities,
    "Busan_sub_cities": Busan_sub_cities,
    "Jeju_sub_cities": Jeju_sub_cities
}


# 데이터 수집 함수
def fetch_city_data(city_list):
    data = []
    for city in city_list:
        page = wiki.page(city)
        if page.exists():
            url = f"https://ko.wikipedia.org/wiki/{city}"
            try:
                response = requests.get(url)
                response.raise_for_status()
            except requests.exceptions.RequestException as e:
                print(f"Error fetching page for {city}: {e}")
                continue

            soup = BeautifulSoup(response.content, 'html.parser')
            table = soup.find('table')

            if table:
                # 기본 데이터 초기화
                population = 0
                area = 0.0
                mascot = ""
                gdp = 0
                si_mok = ""
                si_hwa = ""
                si_jo = ""

                # 테이블 파싱
                for row in table.find_all('tr'):
                    columns = row.find_all(['th', 'td'])
                    if len(columns) == 2:
                        header = columns[0].text.strip()
                        value = columns[1].text.strip()

                        if header == "인구":
                            match = re.search(r'(\d[\d,]*)', value)
                            population = int(match.group(1).replace(',', '')) if match else 0
                        elif header == "면적":
                            area = float(re.sub(r'[^\d.]', '', value)) if value else 0.0
                        elif header == "마스코트":
                            mascot = value
                        elif "GDP" in header:
                            gdp_match = re.search(r'(\d[\d,]*)', value)
                            gdp = int(gdp_match.group(1).replace(',', '')) if gdp_match else 0
                        elif header in ["시목", "도목", "군목", "구목", "나무"]:
                            si_mok = value
                        elif header in ["시화", "도화", "군화", "구화", "꽃"]:
                            si_hwa = value
                        elif header in ["시조", "도조", "군조", "구조", "새"]:
                            si_jo = value

                # 데이터 추가
                data.append({
                    'city': city,
                    'population': population,
                    'extent': area,
                    'GDP': gdp,
                    'mascot': mascot,
                    'tree': si_mok,
                    'flower': si_hwa,
                    'bird': si_jo
                })
    return data

# 그룹별 데이터 수집 및 저장
for group_name, city_list in city_groups.items():
    print(f"\nFetching data for {group_name}...")
    group_data = fetch_city_data(city_list)
    group_df = pd.DataFrame(group_data, columns=columns)
    output_file = f"{group_name}.csv"
    group_df.to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f"Data for {group_name} saved to {output_file}")
