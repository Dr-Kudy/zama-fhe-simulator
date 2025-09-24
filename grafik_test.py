import matplotlib.pyplot as plt
import numpy as np

print("📊 Grafik Testi Başlıyor...")

# Basit veri oluştur
aylar = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs"]
fhe_kullanim = [5, 12, 8, 15, 20]

# Grafik oluştur
plt.figure(figsize=(10, 6))
plt.bar(aylar, fhe_kullanim, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57'])
plt.title('🌙 Zama FHE Kullanım Artışı')
plt.xlabel('Aylar')
plt.ylabel('Kullanım Sayısı')
plt.grid(True, alpha=0.3)

# Kaydet ve göster
plt.savefig('fhe_grafik.png', dpi=300, bbox_inches='tight')
print("✅ Grafik kaydedildi: fhe_grafik.png")
plt.show()

print("🎨 Grafik başarıyla oluşturuldu!")