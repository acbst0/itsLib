"""
itsLib Kullanım Örnekleri
=========================

Bu dosya itsLib kütüphanesinin temel kullanımını gösterir.
"""

from itsLib import ITSClient, ITSAdmin
from itsLib.exceptions import ITSException, ITSValidationError, ITSConnectionError

# ================================================================
# ÖRNEK 1: Basit Client Kullanımı
# ================================================================

def example_simple_check():
    """Tek bir metin kontrolü"""
    print("=" * 60)
    print("ÖRNEK 1: Basit Metin Kontrolü")
    print("=" * 60)
    
    # Client oluştur
    client = ITSClient("https://localhost")
    
    try:
        # Metin kontrolü yap
        result = client.check_text(
            content="""
            Python, güçlü ve öğrenmesi kolay bir programlama dilidir.
            Hem yeni başlayanlar hem de profesyoneller tarafından tercih edilir.
            Veri bilimi, web geliştirme ve otomasyon için idealdir.
            """,
            title="Python Hakkında",
            author="Ahmet Yılmaz"
        )
        
        print(f"\n✓ Metin başarıyla kontrol edildi!")
        print(f"  Metin ID: {result['textid']}")
        print(f"  Cümle sayısı: {result['number-of-sentence']}")
        print(f"  En yüksek benzerlik: %{result['most-similar-percent'] * 100:.1f}")
        
        if result['most-similar-text-id']:
            print(f"  Benzer metin ID: {result['most-similar-text-id']}")
        else:
            print(f"  Benzer metin bulunamadı")
            
    except ITSValidationError as e:
        print(f"✗ Validasyon hatası: {e}")
    except ITSConnectionError as e:
        print(f"✗ Bağlantı hatası: {e}")
    except ITSException as e:
        print(f"✗ Genel hata: {e}")


# ================================================================
# ÖRNEK 2: Sunucu Durumu Kontrolü
# ================================================================

def example_check_status():
    """Sunucu durumunu kontrol et"""
    print("\n" + "=" * 60)
    print("ÖRNEK 2: Sunucu Durumu Kontrolü")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    
    try:
        status = client.get_status()
        
        print(f"\n✓ Sunucu durumu alındı!")
        print(f"  Durum: {status['server-status']}")
        print(f"  Toplam metin: {status['total-text-count']}")
        print(f"  Toplam vektör: {status['total-vector-count']}")
        
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 3: Heatmap Alma ve Analiz
# ================================================================

def example_get_heatmap(text_id: int):
    """Metin benzerlik haritasını al"""
    print("\n" + "=" * 60)
    print(f"ÖRNEK 3: Heatmap Alma (Metin ID: {text_id})")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    
    try:
        heatmap = client.get_heatmap(text_id)
        
        print(f"\n✓ Heatmap alındı!")
        print(f"  Kendi cümle sayısı: {len(heatmap['own-sentences'])}")
        print(f"  Benzer metin cümle sayısı: {len(heatmap['most-similar-sentences'])}")
        print(f"  Benzer metin ID: {heatmap['most-similar-text-id']}")
        
        # İlk 3 cümleyi göster
        print(f"\n  Kendi cümleler (ilk 3):")
        for i, sentence in enumerate(heatmap['own-sentences'][:3], 1):
            print(f"    {i}. {sentence[:60]}...")
        
        # En yüksek benzerlik değerini bul
        max_similarity = max(max(row) for row in heatmap['heatmap'])
        print(f"\n  En yüksek benzerlik: {max_similarity:.3f}")
        
    except ITSValidationError as e:
        print(f"✗ Validasyon hatası: {e}")
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 4: Admin - Toplu Yükleme
# ================================================================

def example_bulk_upload():
    """Toplu metin yükleme"""
    print("\n" + "=" * 60)
    print("ÖRNEK 4: Toplu Metin Yükleme (Admin)")
    print("=" * 60)
    
    admin = ITSAdmin("https://localhost")
    
    # Örnek metinler
    texts = [
        {
            "content": "JavaScript modern web geliştirmede temel bir dildir. React ve Vue.js gibi frameworkler ile güçlü uygulamalar geliştirilir.",
            "title": "JavaScript Rehberi",
            "author": "Mehmet Demir"
        },
        {
            "content": "Machine Learning yapay zeka alanında önemli bir konudur. Python ile TensorFlow ve PyTorch kullanılarak modeller eğitilir.",
            "title": "ML Giriş",
            "author": "Ayşe Kaya"
        },
        {
            "content": "Docker konteyner teknolojisi uygulamaların taşınabilirliğini artırır. Mikro servis mimarilerinde yaygın kullanılır.",
            "title": "Docker Nedir",
            "author": "Ali Yıldız"
        }
    ]
    
    try:
        result = admin.bulk_upload(texts)
        
        print(f"\n✓ Toplu yükleme tamamlandı!")
        print(f"  Yüklenen metin sayısı: {result['uploaded-count']}")
        print(f"  Atanan ID'ler: {result['text-ids']}")
        
        if result.get('errors'):
            print(f"  Hatalar: {len(result['errors'])} metin yüklenemedi")
            
    except ITSValidationError as e:
        print(f"✗ Validasyon hatası: {e}")
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 5: Admin - İstatistik Alma
# ================================================================

def example_get_stats():
    """Sistem istatistiklerini göster"""
    print("\n" + "=" * 60)
    print("ÖRNEK 5: Sistem İstatistikleri (Admin)")
    print("=" * 60)
    
    admin = ITSAdmin("https://localhost")
    
    try:
        stats = admin.get_stats()
        
        print(f"\n✓ İstatistikler alındı!")
        print(f"  Toplam metin: {stats['total-texts']}")
        print(f"  Toplam vektör: {stats['total-vectors']}")
        print(f"  Toplam bağlantı: {stats['total-connections']}")
        print(f"  Veritabanı boyutu: {stats['database-size']}")
        print(f"  Ortalama benzerlik: %{stats['average-similarity'] * 100:.1f}")
        
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 6: Admin - Log Görüntüleme
# ================================================================

def example_get_logs():
    """Sistem loglarını göster"""
    print("\n" + "=" * 60)
    print("ÖRNEK 6: Sistem Logları (Admin)")
    print("=" * 60)
    
    admin = ITSAdmin("https://localhost")
    
    try:
        logs = admin.get_logs(limit=10)
        
        print(f"\n✓ Loglar alındı! (Toplam: {logs['count']})")
        
        for log in logs['logs'][:5]:  # İlk 5'i göster
            print(f"  [{log['timestamp']}] {log['level']}: {log['message']}")
            
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 7: Admin - Metin Detay Bilgisi
# ================================================================

def example_get_text_info(text_id: int):
    """Metin detaylarını göster"""
    print("\n" + "=" * 60)
    print(f"ÖRNEK 7: Metin Detayları (ID: {text_id})")
    print("=" * 60)
    
    admin = ITSAdmin("https://localhost")
    
    try:
        info = admin.get_text_info(text_id)
        
        print(f"\n✓ Metin bilgileri alındı!")
        print(f"  ID: {info['text-id']}")
        print(f"  Başlık: {info['title']}")
        print(f"  Yazar: {info['author']}")
        print(f"  Tarih: {info['upload-date']}")
        print(f"  Cümle sayısı: {info['sentence-count']}")
        print(f"  Bağlantı sayısı: {info['connections']}")
        print(f"\n  İçerik önizleme:")
        print(f"  {info['content'][:200]}...")
        
    except ITSValidationError as e:
        print(f"✗ Validasyon hatası: {e}")
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 8: Admin - Toplu Silme
# ================================================================

def example_bulk_delete(text_ids: list):
    """Toplu metin silme"""
    print("\n" + "=" * 60)
    print(f"ÖRNEK 8: Toplu Silme ({len(text_ids)} metin)")
    print("=" * 60)
    
    admin = ITSAdmin("https://localhost")
    
    try:
        result = admin.bulk_delete(text_ids)
        
        print(f"\n✓ Toplu silme tamamlandı!")
        print(f"  Silinen metin sayısı: {result['deleted-count']}")
        
        if result.get('not-found'):
            print(f"  Bulunamayan ID'ler: {result['not-found']}")
            
    except ITSValidationError as e:
        print(f"✗ Validasyon hatası: {e}")
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 9: Hata Yönetimi
# ================================================================

def example_error_handling():
    """Farklı hata tiplerini yakala"""
    print("\n" + "=" * 60)
    print("ÖRNEK 9: Hata Yönetimi")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    
    # Validasyon hatası
    print("\n1. Boş içerik (Validasyon hatası)")
    try:
        client.check_text("", "Başlık", "Yazar")
    except ITSValidationError as e:
        print(f"  ✓ Beklenen hata yakalandı: {e}")
    
    # Bağlantı hatası
    print("\n2. Geçersiz sunucu (Bağlantı hatası)")
    try:
        bad_client = ITSClient("https://invalid-server.local")
        bad_client.get_status()
    except ITSConnectionError as e:
        print(f"  ✓ Beklenen hata yakalandı: {e}")
    
    # Geçersiz text_id
    print("\n3. Geçersiz text_id (Validasyon hatası)")
    try:
        client.get_heatmap(-1)
    except ITSValidationError as e:
        print(f"  ✓ Beklenen hata yakalandı: {e}")


# ================================================================
# Ana Program
# ================================================================

if __name__ == "__main__":
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 12 + "itsLib Kullanım Örnekleri" + " " * 21 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # Tüm örnekleri çalıştır
    example_simple_check()
    example_check_status()
    
    # Eğer sistemde metin varsa, heatmap örneğini çalıştır
    # example_get_heatmap(1)  # Metin ID'si 1 olan için
    
    example_bulk_upload()
    example_get_stats()
    example_get_logs()
    
    # Eğer metin bilgisi almak isterseniz
    # example_get_text_info(1)
    
    # Toplu silme örneği (dikkatli kullanın!)
    # example_bulk_delete([1, 2, 3])
    
    example_error_handling()
    
    print("\n" + "=" * 60)
    print("Tüm örnekler tamamlandı!")
    print("=" * 60 + "\n")
