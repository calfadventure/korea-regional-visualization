from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_page, name='main_page'),  # 메인 페이지
    path('get-region-info/', views.get_region_info, name='get_region_info'),
]

