"""
Görselleştirme Örnekleri - ITSVisualizer
========================================

Bu dosya ITSVisualizer'ın kullanımını gösterir.
"""

from itsLib import ITSClient, ITSVisualizer
from itsLib.exceptions import ITSException

# ================================================================
# ÖRNEK 1: Basit Heatmap Görselleştirme
# ================================================================

def example_basic_heatmap(text_id: int):
    """Basit heatmap oluştur"""
    print("=" * 60)
    print(f"ÖRNEK 1: Basit Heatmap Görselleştirme (Metin ID: {text_id})")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    visualizer = ITSVisualizer()
    
    try:
        # Heatmap verisini al
        heatmap_data = client.get_heatmap(text_id)
        
        # Görseli oluştur ve kaydet
        visualizer.plot_heatmap(
            heatmap_data,
            save_path=f"heatmap_{text_id}.png",
            show=True,
            figsize=(14, 10)
        )
        
        print(f"\n✓ Heatmap başarıyla oluşturuldu!")
        
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 2: Özelleştirilmiş Heatmap
# ================================================================

def example_custom_heatmap(text_id: int):
    """Özel stil ve boyutta heatmap"""
    print("\n" + "=" * 60)
    print(f"ÖRNEK 2: Özelleştirilmiş Heatmap (Metin ID: {text_id})")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    
    # Özel stil ve yüksek DPI
    visualizer = ITSVisualizer(
        style="seaborn",  # Seaborn stili
        dpi=150           # Yüksek çözünürlük
    )
    
    try:
        heatmap_data = client.get_heatmap(text_id)
        
        # Özel parametrelerle görselleştir
        visualizer.plot_heatmap(
            heatmap_data,
            save_path=f"heatmap_custom_{text_id}.png",
            show=True,
            figsize=(16, 12),
            title=f"Metin #{text_id} - Detaylı Benzerlik Analizi",
            show_sentences=True,
            max_sentence_length=50
        )
        
        print(f"\n✓ Özelleştirilmiş heatmap oluşturuldu!")
        
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 3: Benzerlik Dağılımı
# ================================================================

def example_distribution(text_id: int):
    """Benzerlik dağılımını görselleştir"""
    print("\n" + "=" * 60)
    print(f"ÖRNEK 3: Benzerlik Dağılımı (Metin ID: {text_id})")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    visualizer = ITSVisualizer()
    
    try:
        heatmap_data = client.get_heatmap(text_id)
        
        # Histogram ve box plot
        visualizer.plot_similarity_distribution(
            heatmap_data,
            save_path=f"distribution_{text_id}.png",
            show=True,
            figsize=(12, 6)
        )
        
        print(f"\n✓ Dağılım grafiği oluşturuldu!")
        
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 4: En İyi Eşleşmeler
# ================================================================

def example_top_matches(text_id: int, top_n: int = 15):
    """En yüksek benzerlik eşleşmelerini göster"""
    print("\n" + "=" * 60)
    print(f"ÖRNEK 4: En İyi {top_n} Eşleşme (Metin ID: {text_id})")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    visualizer = ITSVisualizer()
    
    try:
        heatmap_data = client.get_heatmap(text_id)
        
        # En iyi eşleşmeleri göster
        visualizer.plot_top_matches(
            heatmap_data,
            top_n=top_n,
            save_path=f"top_matches_{text_id}.png",
            show=True,
            figsize=(14, 8)
        )
        
        print(f"\n✓ En iyi {top_n} eşleşme gösterildi!")
        
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 5: Kapsamlı Rapor
# ================================================================

def example_full_report(text_id: int):
    """Tüm analizleri içeren rapor"""
    print("\n" + "=" * 60)
    print(f"ÖRNEK 5: Kapsamlı Analiz Raporu (Metin ID: {text_id})")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    visualizer = ITSVisualizer(dpi=120)
    
    try:
        heatmap_data = client.get_heatmap(text_id)
        
        # Özet rapor oluştur
        visualizer.plot_summary_report(
            heatmap_data,
            save_path=f"report_{text_id}.png",
            show=True,
            figsize=(16, 12)
        )
        
        print(f"\n✓ Kapsamlı rapor oluşturuldu!")
        
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 6: Toplu Görselleştirme
# ================================================================

def example_batch_visualization(text_ids: list):
    """Birden fazla metin için görselleştirme"""
    print("\n" + "=" * 60)
    print(f"ÖRNEK 6: Toplu Görselleştirme ({len(text_ids)} metin)")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    visualizer = ITSVisualizer(style="seaborn", dpi=100)
    
    success_count = 0
    
    for text_id in text_ids:
        try:
            print(f"\n  📊 Metin {text_id} işleniyor...")
            heatmap_data = client.get_heatmap(text_id)
            
            # Her metin için rapor oluştur
            visualizer.plot_summary_report(
                heatmap_data,
                save_path=f"batch_report_{text_id}.png",
                show=False  # Toplu işlemde gösterme
            )
            
            success_count += 1
            print(f"    ✓ Başarılı")
            
        except ITSException as e:
            print(f"    ✗ Hata: {e}")
    
    print(f"\n✓ {success_count}/{len(text_ids)} metin başarıyla görselleştirildi!")


# ================================================================
# ÖRNEK 7: Figure Objesi ile Çalışma
# ================================================================

def example_figure_object(text_id: int):
    """Figure objesini al ve özelleştir"""
    print("\n" + "=" * 60)
    print(f"ÖRNEK 7: Figure Objesi ile Çalışma (Metin ID: {text_id})")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    visualizer = ITSVisualizer()
    
    try:
        heatmap_data = client.get_heatmap(text_id)
        
        # Figure objesini al (gösterme)
        fig = visualizer.plot_heatmap(
            heatmap_data,
            show=False
        )
        
        print(f"\n✓ Figure objesi oluşturuldu!")
        print(f"  Figure boyutu: {fig.get_size_inches()}")
        print(f"  DPI: {fig.dpi}")
        
        # Figure'ü farklı formatlarda kaydet
        fig.savefig(f"heatmap_{text_id}.png", dpi=150, bbox_inches='tight')
        fig.savefig(f"heatmap_{text_id}.pdf", bbox_inches='tight')
        fig.savefig(f"heatmap_{text_id}.svg", bbox_inches='tight')
        
        print(f"\n  ✓ PNG, PDF ve SVG formatlarında kaydedildi!")
        
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# ÖRNEK 8: Farklı Stiller
# ================================================================

def example_different_styles(text_id: int):
    """Farklı matplotlib stilleri ile görselleştirme"""
    print("\n" + "=" * 60)
    print(f"ÖRNEK 8: Farklı Stiller (Metin ID: {text_id})")
    print("=" * 60)
    
    client = ITSClient("https://localhost")
    
    styles = ["default", "seaborn", "ggplot", "bmh"]
    
    try:
        heatmap_data = client.get_heatmap(text_id)
        
        for style in styles:
            print(f"\n  🎨 Stil: {style}")
            
            visualizer = ITSVisualizer(style=style, dpi=100)
            visualizer.plot_heatmap(
                heatmap_data,
                save_path=f"heatmap_{text_id}_{style}.png",
                show=False,
                figsize=(12, 8)
            )
            
            print(f"    ✓ Kaydedildi: heatmap_{text_id}_{style}.png")
        
        print(f"\n✓ {len(styles)} farklı stilde heatmap oluşturuldu!")
        
    except ITSException as e:
        print(f"✗ Hata: {e}")


# ================================================================
# Ana Program
# ================================================================

if __name__ == "__main__":
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "ITSVisualizer Kullanım Örnekleri" + " " * 16 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # Test için metin ID'si (sistemde mevcut bir ID kullanın)
    test_text_id = 1
    
    # Örnekleri çalıştır
    # Not: Her örneği tek tek çalıştırabilirsiniz
    
    # example_basic_heatmap(test_text_id)
    # example_custom_heatmap(test_text_id)
    # example_distribution(test_text_id)
    # example_top_matches(test_text_id, top_n=15)
    # example_full_report(test_text_id)
    
    # Toplu işlem örneği
    # example_batch_visualization([1, 2, 3, 4, 5])
    
    # Figure objesi örneği
    # example_figure_object(test_text_id)
    
    # Farklı stiller örneği
    # example_different_styles(test_text_id)
    
    print("\n" + "=" * 60)
    print("Örnekleri çalıştırmak için ilgili satırların")
    print("yorum işaretlerini kaldırın.")
    print("=" * 60 + "\n")
