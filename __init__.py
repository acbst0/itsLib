"""
itsLib - Intihal Tespit Sistemi Kütüphanesi
============================================

İntihal tespit sistemini kolayca entegre etmek için geliştirilmiş Python kütüphanesi.

Özellikler:
- Basit API arayüzü
- Client ve Admin yetkilendirme desteği
- SSL/HTTPS desteği (self-signed sertifika uyumlu)
- Detaylı hata yönetimi
- Heatmap görselleştirme (opsiyonel)

Kurulum:
    pip install -e .
    pip install -e .[viz]  # Görselleştirme özellikleri ile

Kullanım:
    from itsLib import ITSClient, ITSAdmin, ITSVisualizer
    
    # Client işlemleri
    client = ITSClient("https://intihal-server.local")
    result = client.check_text("Kontrol edilecek metin", "Başlık", "Yazar")
    
    # Admin işlemleri
    admin = ITSAdmin("https://intihal-server.local")
    result = admin.bulk_upload([...])
    
    # Görselleştirme
    visualizer = ITSVisualizer()
    heatmap_data = client.get_heatmap(123)
    visualizer.plot_heatmap(heatmap_data, save_path="heatmap.png")

Lisans: MIT
"""

__version__ = "1.0.0"
__author__ = "İntihal Tespit Sistemi"

from .client import ITSClient
from .admin import ITSAdmin
from .exceptions import ITSException, ITSConnectionError, ITSValidationError, ITSAuthError

# Opsiyonel: matplotlib kurulu ise ITSVisualizer'ı import et
try:
    from .visualizer import ITSVisualizer
    _has_visualizer = True
except ImportError:
    _has_visualizer = False
    ITSVisualizer = None

__all__ = ["ITSClient", "ITSAdmin", "ITSException", "ITSConnectionError", 
           "ITSValidationError", "ITSAuthError"]

if _has_visualizer:
    __all__.append("ITSVisualizer")
