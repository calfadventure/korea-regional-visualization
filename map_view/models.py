from django.db import models

# Main Cities
class MainCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city

# 서울 Sub Cities
class SeoulSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city

# 경기 Sub Cities
class GyeonggiSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city

# 강원 Sub Cities
class GangwonSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city

# 인천 Sub Cities
class IncheonSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city

# 충청북도 Sub Cities
class ChungbukSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city

# 충청남도 Sub Cities
class ChungnamSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city
# 경상북도 Sub Cities
class GyeongbukSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city

# 경상남도 Sub Cities
class GyeongnamSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city


# 전라북도 Sub Cities
class JeobukSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city

# 전라남도 Sub Cities
class JeonamSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city

# 부산 Sub Cities
class BusanSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city

# 제주 Sub Cities
class JejuSubCities(models.Model):
    city = models.CharField(max_length=255, unique=True)
    population = models.IntegerField(default=0)
    extent = models.FloatField(default=0.0)
    gdp = models.BigIntegerField(default=0)
    mascot = models.CharField(max_length=255, null=True, blank=True)
    tree = models.CharField(max_length=255, null=True, blank=True)
    flower = models.CharField(max_length=255, null=True, blank=True)
    bird = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return self.city
