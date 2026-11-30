import numpy as np

# 1. Elimizdeki ham model çıktıları:
tespitler = [
    {"sinif": "iha", "kutu": (120, 80, 260, 180), "skor": 0.94},
    {"sinif": "bulut", "kutu": (10, 10, 90, 60), "skor": 0.35},
    {"sinif": "ucak", "kutu": (400, 200, 520, 290), "skor": 0.81},
]

# GÖREV 1: List comprehension kullanarak skoru 0.60'tan büyük olan tespitleri 'filtrelenmis' listesine al.
filtrelenmis = [t for t in tespitler if t["skor"] > 0.60]
# buraya kodunu yaz
def alan_hesapla(kutu):
    x1, y1, x2, y2 = kutu
    return (x2 - x1) * (y2 - y1)

for idx, tespit in enumerate(filtrelenmis, start=1):
    alan = alan_hesapla(tespit["kutu"])
    print(f"{idx}. {tespit['sinif']} | Skor: {tespit['skor']} | Alan: {alan} piksel")
# GÖREV 2: Kutu alanını (genişlik * yükseklik) hesaplayan bir fonksiyon yaz ve her geçerli tespitin sınıfını, skorunu ve alanını ekrana yazdır.
# İpucu: genislik = x2 - x1, yukseklik = y2 - y1

print("NumPy sürümü doğrulandı:", np.__version__)