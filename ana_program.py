# ZAMA FHE ANA PROGRAMI - GÜNCELLENMİŞ ve DÜZELTİLMİŞ
import matplotlib.pyplot as plt
import time
from fhe_simulator import fhe_demo, FHE_Simulator, advanced_fhe_test

def menu_goster():
    print("\n" + "="*50)
    print("🎯 ZAMA FHE ANALİZ PROGRAMI")
    print("="*50)
    print("1. 🔐 Temel FHE Simülasyon Demo")
    print("2. 🔬 Gelişmiş FHE Testleri") 
    print("3. 📊 Grafik Oluştur")
    print("4. ⚡ Performans Analizi")
    print("5. 🔧 Tekil FHE Testi")
    print("6. ❌ Çıkış")
    print("="*50)

def temel_fhe_demo():
    """Tam FHE demo çalıştır"""
    print("\n🔐 Temel FHE Simülasyon Demo Başlatılıyor...")
    print("💡 Küçük sayılarla (0-10) test yapıyoruz...")
    fhe_demo()

def gelismis_testler():
    """Gelişmiş FHE testleri"""
    print("\n🔬 Gelişmiş FHE Testleri Başlatılıyor...")
    advanced_fhe_test()

def grafik_olustur():
    print("\n📊 FHE Süreç Grafiği Oluşturuluyor...")
    
    try:
        # FHE işlem akışı
        stages = ['Veri Girişi', 'Şifreleme', 'Şifreli Hesaplama', 'Deşifreleme', 'Sonuç']
        times = [1, 15, 10, 12, 1]  # ms cinsinden
        
        plt.figure(figsize=(12, 6))
        
        # İşlem akış grafiği
        plt.subplot(1, 2, 1)
        bars = plt.bar(stages, times, color=['#4CAF50', '#2196F3', '#FF9800', '#9C27B0', '#607D8B'])
        plt.title('🔐 FHE İşlem Akışı - Zama Teknolojisi')
        plt.ylabel('Göreceli Süre (ms)')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        
        # Değerleri göster
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height}ms', ha='center', va='bottom', fontsize=9)
        
        # Başarı oranı grafiği
        plt.subplot(1, 2, 2)
        operations = ['Toplama', 'Çarpma', 'Şifreleme', 'Deşifreleme']
        success_rates = [85, 70, 95, 90]  # Yüzde olarak
        
        plt.pie(success_rates, labels=operations, autopct='%1.0f%%', 
                colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
        plt.title('✅ FHE İşlem Başarı Oranları')
        
        plt.tight_layout()
        plt.savefig('fhe_surec_grafigi.png', dpi=300, bbox_inches='tight')
        print("✅ Grafik kaydedildi: fhe_surec_grafigi.png")
        plt.show()
        
    except Exception as e:
        print(f"❌ Grafik oluşturma hatası: {e}")

def performans_analizi():
    print("\n⚡ FHE Performans Analizi Başlatılıyor...")
    
    try:
        fhe = FHE_Simulator()
        
        print("🧪 50 işlem için performans testi...")
        start_time = time.time()
        
        basarili = 0
        for i in range(1, 51):  # 1'den 50'ye kadar
            result = fhe.encrypted_operation(i, i+1, '+')
            if result == (i + (i+1)):  # Doğru sonuç kontrolü
                basarili += 1
        
        total_time = (time.time() - start_time) * 1000  # ms
        
        print(f"\n📊 PERFORMANS SONUÇLARI:")
        print(f"   ⏱️  Toplam süre: {total_time:.2f} ms")
        print(f"   ✅ Başarılı işlemler: {basarili}/50")
        print(f"   📈 Başarı oranı: {(basarili/50)*100:.1f}%")
        print(f"   🚀 Ortalama işlem süresi: {total_time/50:.2f} ms")
        
        if basarili >= 40:
            print("   🎉 PERFORMANS: MÜKEMMEL!")
        elif basarili >= 30:
            print("   👍 PERFORMANS: İYİ")
        else:
            print("   ⚠️  PERFORMANS: GELİŞTİRME GEREKİYOR")
            
    except Exception as e:
        print(f"❌ Performans testi hatası: {e}")

def tekil_fhe_testi():
    """Kullanıcının istediği işlemi yapar"""
    print("\n🔧 Özel FHE Testi")
    print("💡 0-10 arası küçük sayılar kullanın")
    
    try:
        a = int(input("İlk sayıyı girin (0-10): "))
        b = int(input("İkinci sayıyı girin (0-10): "))
        op = input("İşlem türü (+, *): ")
        
        if a > 10 or b > 10 or a < 0 or b < 0:
            print("⚠️  UYARI: 0-10 arası sayılar daha iyi sonuç verir")
        
        fhe = FHE_Simulator()
        result = fhe.encrypted_operation(a, b, op)
        
        # Normal sonuçla karşılaştır
        if op == '+':
            normal = a + b
        elif op == '*':
            normal = a * b
        else:
            print("❌ Sadece + veya * işlemleri destekleniyor")
            return
        
        print(f"\n🎯 KARŞILAŞTIRMA:")
        print(f"   📐 Normal: {a} {op} {b} = {normal}")
        print(f"   🔐 FHE:    {a} {op} {b} = {result}")
        
        if normal == result:
            print("   ✅ FHE DOĞRU ÇALIŞTI! Mükemmel!")
        else:
            print(f"   ⚠️  Fark var (Beklenen: {normal})")
            print("   💡 Bu bir simülasyon - gerçek FHE daha hassas")
            
    except ValueError:
        print("❌ Geçersiz sayı! Lütfen rakam girin.")
    except Exception as e:
        print(f"❌ Test hatası: {e}")

# ANA PROGRAM DÖNGÜSÜ
def main():
    print("🌐 ZAMA FHE ANALİZ PROGRAMINA HOŞGELDİNİZ!")
    print("💡 Bu program FHE teknolojisini simüle ve görselleştirir")
    print("📚 Öğretici bir araç olarak tasarlanmıştır")
    
    while True:
        menu_goster()
        secim = input("Seçiminiz (1-6): ")
        
        if secim == "1":
            temel_fhe_demo()
        elif secim == "2":
            gelismis_testler()
        elif secim == "3":
            grafik_olustur()
        elif secim == "4":
            performans_analizi()
        elif secim == "5":
            tekil_fhe_testi()
        elif secim == "6":
            print("👋 Programdan çıkılıyor...")
            break
        else:
            print("❌ Geçersiz seçim! 1-6 arası sayı girin.")
        
        input("\nDevam etmek için Enter'a basın...")

    print("\n🎉 Zama FHE Simülasyon Programı Tamamlandı!")
    print("🚀 Bu projeyi Zama Creator Program için kullanabilirsiniz!")
    print("📧 Geri bildirimleriniz için: [Twitter hesabınız]")

if __name__ == "__main__":
    main()