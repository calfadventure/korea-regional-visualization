from django.shortcuts import render
from django.http import JsonResponse
from .models import *  
from django.apps import apps


def main_page(request):
    return render(request, 'map_view/main_page.html')


# 지역 이름 매핑
GEOJSON_TO_DB_NAME = {
    "Gangwon-do": "강원특별자치도",
    "Gyeonggi-do": "경기도",
    "Chungcheongnam-do": "충청남도",
    "Jeollanam-do": "전라남도",
    "Jeollabuk-do": "전라북도",
    "Gyeongsangnam-do": "경상남도",
    "Gyeongsangbuk-do": "경상북도",
    "Seoul": "서울특별시",
    "Busan": "부산광역시",
    "Incheon": "인천광역시",
    "Daegu": "대구광역시",
    "Gwangju": "광주광역시",
    "Daejeon": "대전광역시",
    "Ulsan": "울산광역시",
    "Sejong": "세종특별자치시",
    "Jeju": "제주특별자치도"
}

# 검색 대상 모델 이름들
SUBCITY_MODELS = [
    "MainCities",
    "SeoulSubCities",
    "GyeonggiSubCities",
    "GangwonSubCities",
    "IncheonSubCities",
    "ChungbukSubCities",
    "ChungnamSubCities",
    "GyeongbukSubCities",
    "GyeongnamSubCities",
    "JeobukSubCities",
    "JeonamSubCities",
    "BusanSubCities",
    "JejuSubCities",
]

def get_region_info(request):
    region_name = request.GET.get('region_name', '').strip()

    if not region_name:
        return JsonResponse({'success': False, 'error': '검색어를 입력하세요.'})

    parent_region = None
    parent_extent = 0
    parent_population = 0

    for model_name in SUBCITY_MODELS:
        try:
            model = apps.get_model('map_view', model_name)
            region = model.objects.get(city__icontains=region_name)

            largest_region_extent = model.objects.order_by('-extent').first()
            largest_region_population = model.objects.order_by('-population').first()

            # 상위 5개 도시 데이터
            population_top5 = list(model.objects.order_by('-population')[1:6].values('city', 'population'))
            area_top5 = list(model.objects.order_by('-extent')[1:6].values('city', 'extent'))

            parent_region = largest_region_extent.city
            parent_extent = largest_region_extent.extent
            parent_population = largest_region_population.population

            data = {
                'city': region.city,
                'population': region.population,
                'extent': region.extent,
                'gdp': region.gdp,
                'mascot': region.mascot,
                'tree': region.tree,
                'flower': region.flower,
                'bird': region.bird,
                'total_extent': parent_extent,
                'total_population': parent_population,
                'total_region_extent_name': parent_region,
                'total_region_population_name': parent_region,
                'population_top5': population_top5,
                'area_top5': area_top5,
            }
            return JsonResponse({'success': True, 'data': data})
        except LookupError:
            continue
        except model.DoesNotExist:
            continue
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': f"'{region_name}' 지역 정보를 찾을 수 없습니다."})