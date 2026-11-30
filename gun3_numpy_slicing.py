import numpy as np
# 0 ile 255 arasında rastgele piksellerden oluşan 720p (720x1280) bir görüntü oluşturalım
kamera_karesi = np.random.randint(0, 256, size=(720, 1280, 3), dtype=np.uint8)

print("Orijinal goruntu boyutu:", kamera_karesi.shape)
print("Veri tipi:", kamera_karesi.dtype)

# Modelin bulduğu tespit kutusu: (x1=300, y1=150, x2=600, y2=400)
# GÖREV 1: Bu koordinatları kullanarak kamera_karesi içinden ilgili bölgeyi kesip 'tespit_kesiti' değişkenine ata.
# (Dikkat: Önce y aralığı, sonra x aralığı yazılır!)
tespit_kesiti = kamera_karesi[150:400, 300:600]

# GÖREV 2: kamera_karesi dizisinin sadece 2. indeksli (son) renk kanalını 'son_kanal' değişkenine ata.
son_kanal = kamera_karesi[:, :, 2]
# GÖREV 3: Oluşturduğun iki yeni dizinin .shape değerlerini ekrana yazdır.
print("Kesit boyutu:", tespit_kesiti.shape)
print("Son kanal boyutu:", son_kanal.shape)