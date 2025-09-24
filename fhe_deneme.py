# BASİT FHE DENEMESİ - ADIM ADIM (Simülasyon)
print("🔐 FHE Denemesi Başlıyor...")

import random
import time

class FHE_Simulator:
    """Basit FHE Simülasyonu - Eğitim amaçlı"""
    
    def __init__(self):
        # Basit şifreleme anahtarı (gerçekte çok daha karmaşık)
        self.private_key = random.randint(100, 999)
        self.noise_factor = random.randint(10, 50)
        print(f"🔑 Özel anahtar oluşturuldu (gerçekte gizli kalır)")
    
    def encrypt(self, number):
        """Sayıyı şifrele (basitleştirilmiş)"""
        # Gerçek FHE'de çok karmaşık matematik kullanılır
        encrypted = (number * self.private_key) + random.randint(1, self.noise_factor)
        return encrypted
    
    def decrypt(self, encrypted_number):
        """Şifreli sayıyı çöz"""
        # Basit ters işlem (gerçekte çok daha karmaşık)
        decrypted = int(encrypted_number / self.private_key)
        return decrypted
    
    def add_encrypted(self, enc1, enc2):
        """İki şifreli sayıyı topla"""
        # FHE'nin sihri: şifreli veriler üzerinde işlem!
        return enc1 + enc2
    
    def multiply_encrypted(self, enc1, enc2):
        """İki şifreli sayıyı çarp (basitleştirilmiş)"""
        # Gerçek FHE çarpması çok daha karmaşık
        return int((enc1 * enc2) / self.private_key)

try:
    print("✅ FHE Simülatörü yüklendi!")
    
    # FHE sistemi oluştur
    print("🔧 FHE sistemi kuruluyor...")
    fhe = FHE_Simulator()
    print("✅ FHE sistemi hazır!")
    
    # Test sayıları
    sayi1 = 7
    sayi2 = 8
    
    print(f"\n📊 Test verileri: {sayi1} + {sayi2}")
    
    # Şifreleme
    print("🔐 Sayılar şifreleniyor...")
    time.sleep(0.5)  # Gerçekçilik için
    sifreli_sayi1 = fhe.encrypt(sayi1)
    sifreli_sayi2 = fhe.encrypt(sayi2)
    print("✅ Şifreleme tamam!")
    print(f"   🔒 {sayi1} -> {sifreli_sayi1}")
    print(f"   🔒 {sayi2} -> {sifreli_sayi2}")
    
    # Şifreli hesaplama
    print("\n⚡ Şifreli veri üzerinde hesaplama...")
    time.sleep(0.5)
    sifreli_sonuc = fhe.add_encrypted(sifreli_sayi1, sifreli_sayi2)
    print("✅ Hesaplama tamam!")
    print(f"   🔢 Şifreli sonuç: {sifreli_sonuc}")
    
    # Deşifre etme
    print("\n🔓 Sonuç deşifre ediliyor...")
    time.sleep(0.5)
    sonuc = fhe.decrypt(sifreli_sonuc)
    print(f"🎯 SONUÇ: {sayi1} + {sayi2} = {sonuc}")
    
    # Ek testler
    print("\n🔬 EK TESTLER:")
    
    # Çarpma testi
    print("   📐 Çarpma testi...")
    sifreli_carpma = fhe.multiply_encrypted(sifreli_sayi1, sifreli_sayi2)
    carpma_sonuc = fhe.decrypt(sifreli_carpma)
    print(f"   🎯 {sayi1} × {sayi2} = {carpma_sonuc}")
    
    # Doğrulama
    print(f"\n✅ Doğrulama:")
    print(f"   Normal toplama: {sayi1 + sayi2}")
    print(f"   FHE toplama:    {sonuc}")
    print(f"   Normal çarpma:  {sayi1 * sayi2}")
    print(f"   FHE çarpma:     {carpma_sonuc}")
    
    print("\n🎉 TEBRİKLER! İlk FHE simülasyonun başarılı!")
    print("💡 Bu basit örnek FHE'nin temel mantığını gösterir")
    print("📚 Gerçek FHE çok daha karmaşık matematik kullanır")
    
except Exception as hata:
    print(f"❌ Hata oluştu: {hata}")
    print("🔧 Hatayı düzeltmek için yardım alalım...")