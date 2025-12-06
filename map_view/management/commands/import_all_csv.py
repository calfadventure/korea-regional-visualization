import os
import csv
from django.core.management.base import BaseCommand
from map_view.models import (
    MainCities, SeoulSubCities, GyeonggiSubCities, GangwonSubCities,
    IncheonSubCities, ChungbukSubCities, ChungnamSubCities,
    JeobukSubCities, JeonamSubCities, BusanSubCities, JejuSubCities, GyeongbukSubCities, GyeongnamSubCities
)

class Command(BaseCommand):
    help = "Import all CSV files into their corresponding database tables"

    def handle(self, *args, **kwargs):
        # CSV 파일과 모델 매핑
        csv_model_map = {
            "main_cities.csv": MainCities,
            "Seoul_sub_cities.csv": SeoulSubCities,
            "Gyeonggi_sub_cities.csv": GyeonggiSubCities,
            "Gangwon_sub_cities.csv": GangwonSubCities,
            "Incheon_sub_cities.csv": IncheonSubCities,
            "Chungbuk_sub_cities.csv": ChungbukSubCities,
            "Chungnam_sub_cities.csv": ChungnamSubCities,
            "Gyeongbuk_sub_cities.csv":GyeongbukSubCities, 
            "Gyeongnam_sub_cities.csv":GyeongnamSubCities,
            "Jeobuk_sub_cities.csv": JeobukSubCities,
            "Jeonam_sub_cities.csv": JeonamSubCities,
            "Busan_sub_cities.csv": BusanSubCities,
            "Jeju_sub_cities.csv": JejuSubCities,
        }

        # CSV 파일이 저장된 디렉토리 설정
        csv_directory = os.path.join(os.getcwd(), "csv_file")  # CSV 파일 경로
        if not os.path.exists(csv_directory):
            self.stdout.write(self.style.ERROR(f"CSV directory does not exist: {csv_directory}"))
            return

        # 각 CSV 파일 처리
        for csv_file, model in csv_model_map.items():
            file_path = os.path.join(csv_directory, csv_file)
            if not os.path.exists(file_path):
                self.stdout.write(self.style.WARNING(f"File not found: {csv_file}, skipping..."))
                continue

            self.stdout.write(f"Processing {csv_file} into {model.__name__}...")

            with open(file_path, 'r', encoding='utf-8-sig') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    model.objects.update_or_create(
                        city=row['city'],
                        defaults={
                            'population': int(row['population']),
                            'extent': float(row['extent']),
                            'gdp': int(row['GDP']),
                            'mascot': row.get('mascot', ''),
                            'tree': row.get('tree', ''),
                            'flower': row.get('flower', ''),
                            'bird': row.get('bird', ''),
                        }
                    )

        self.stdout.write(self.style.SUCCESS("All CSV files have been imported successfully."))
