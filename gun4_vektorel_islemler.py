import numpy as np

# 720x1280 boyutunda rastgele bir kamera görüntüsü oluşturalım
kamera_karesi = np.random.randint(0, 256, size=(720, 1280, 3), dtype=np.uint8)

# GÖREV 1 (Normalizasyon): kamera_karesi dizisini 255.0'a bölerek 0.0 - 1.0 arasına çek.
# Neden: Yapay zekâ modeline vermeden önce sayıları küçültmek için.
normalize_goruntu = kamera_karesi/255.0

# GÖREV 2 (Broadcasting ve Taşma Koruması):
# Aşağıdaki kanal_ekle dizisini kamera_karesi ile topla ve taşma olmaması için np.clip(..., 0, 255) içine al.
# İpucu: np.clip(kamera_karesi.astype(np.int16) + kanal_ekle, 0, 255).astype(np.uint8)
kanal_ekle = np.array([50, 0, 0])
guclendirilmis = np.clip(kamera_karesi.astype(np.int16) + kanal_ekle, 0, 255).astype(np.uint8)

# GÖREV 3 (Boolean Maskeleme):
# Orijinal kamera_karesi içindeki değeri 240'tan büyük olan piksellerin maskesini çıkar
# ve np.sum() ile bu koşulu sağlayan toplam kaç değer olduğunu hesapla.
yuksek_parlaklik_maskesi =kamera_karesi>240
toplam_parlak = np.sum(yuksek_parlaklik_maskesi)

print("Normalize min-max:", normalize_goruntu.min(), normalize_goruntu.max())
print("Guclendirilmis veri tipi:", guclendirilmis.dtype)
print("240'tan buyuk deger sayisi:", toplam_parlak)