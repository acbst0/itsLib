"""
ITSClient - Client (İstemci) İşlemleri
======================================

Metin intihal kontrolü için kullanılan client sınıfı.
"""

import requests
import urllib3
from typing import Dict, Any, Optional
from .exceptions import ITSConnectionError, ITSValidationError, ITSTimeoutError

# SSL uyarılarını kapat
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class ITSClient:
    """İntihal Tespit Sistemi - Client API İstemcisi
    
    Örnek Kullanım:
        >>> client = ITSClient("https://intihal-server.local")
        >>> result = client.check_text(
        ...     "Kontrol edilecek metin içeriği",
        ...     "Metin Başlığı",
        ...     "Yazar Adı"
        ... )
        >>> print(result['most-similar-percent'])
    """
    
    def __init__(self, base_url: str, timeout: int = 300):
        """ITSClient başlatıcı
        
        Args:
            base_url: API sunucu adresi (örn: "https://intihal-server.local")
            timeout: İstek zaman aşımı süresi (saniye)
        """
        self.base_url = base_url.rstrip('/')
        self.endpoint = f"{self.base_url}/server/"
        self.timeout = timeout
        self.session = requests.Session()
        self.session.verify = False  # Self-signed SSL için
        self.headers = {
            "Content-Type": "application/json",
            "Authorization-Type": "client"
        }
    
    def check_text(self, content: str, title: str, author: str) -> Dict[str, Any]:
        """Metin intihal kontrolü yap
        
        Args:
            content: Kontrol edilecek metin içeriği
            title: Metin başlığı
            author: Yazar adı
            
        Returns:
            API yanıtı (dictionary):
                - textid: Atanan metin ID
                - number-of-sentence: Cümle sayısı
                - most-similar-percent: En yüksek benzerlik oranı (0-1)
                - most-similar-text-id: En benzer metnin ID'si
                - similar-texts-ids: Benzer metinlerin ID listesi
                - sentence-matches: Cümle eşleşmeleri
                
        Raises:
            ITSValidationError: Geçersiz parametre
            ITSConnectionError: Bağlantı hatası
            ITSTimeoutError: Zaman aşımı
            
        Örnek:
            >>> result = client.check_text(
            ...     "Python güçlü bir programlama dilidir.",
            ...     "Python Hakkında",
            ...     "Ahmet Yılmaz"
            ... )
            >>> print(f"Benzerlik: %{result['most-similar-percent'] * 100:.1f}")
        """
        # Validasyon
        if not content or not content.strip():
            raise ITSValidationError("Metin içeriği boş olamaz")
        if not title or not title.strip():
            raise ITSValidationError("Başlık boş olamaz")
        if not author or not author.strip():
            raise ITSValidationError("Yazar adı boş olamaz")
        
        data = {
            "base-text-content": content.strip(),
            "title": title.strip(),
            "author": author.strip()
        }
        
        try:
            response = self.session.post(
                self.endpoint,
                json=data,
                headers=self.headers,
                timeout=self.timeout
            )
            
            if response.status_code == 200:
                result = response.json()
                # API textid döner ama biz text-id olarak normalize edelim
                if 'textid' in result:
                    result['text-id'] = result['textid']
                return result
            else:
                raise ITSConnectionError(
                    f"API hatası: {response.status_code} - {response.text[:200]}"
                )
                
        except requests.exceptions.Timeout:
            raise ITSTimeoutError(f"İstek {self.timeout} saniye içinde tamamlanamadı")
        except requests.exceptions.ConnectionError:
            raise ITSConnectionError(f"Sunucuya bağlanılamadı: {self.base_url}")
        except Exception as e:
            if isinstance(e, (ITSValidationError, ITSConnectionError, ITSTimeoutError)):
                raise
            raise ITSConnectionError(f"Beklenmeyen hata: {str(e)}")
    
    def get_status(self) -> Dict[str, Any]:
        """Sunucu durumunu sorgula
        
        Returns:
            Sunucu durum bilgisi:
                - server-status: "on" veya "off"
                - total-text-count: Toplam metin sayısı
                - total-vector-count: Toplam vektör sayısı
                
        Raises:
            ITSConnectionError: Bağlantı hatası
            
        Örnek:
            >>> status = client.get_status()
            >>> print(f"Sunucu: {status['server-status']}")
            >>> print(f"Toplam metin: {status['total-text-count']}")
        """
        params = {"type": "status"}
        
        try:
            response = self.session.get(
                self.endpoint,
                params=params,
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                raise ITSConnectionError(
                    f"Durum sorgulanamadı: {response.status_code}"
                )
                
        except requests.exceptions.Timeout:
            raise ITSTimeoutError("Durum sorgulama zaman aşımına uğradı")
        except requests.exceptions.ConnectionError:
            raise ITSConnectionError(f"Sunucuya bağlanılamadı: {self.base_url}")
    
    def get_heatmap(self, text_id: int) -> Dict[str, Any]:
        """Metin benzerlik haritasını al
        
        Args:
            text_id: Sorgulanacak metin ID'si
            
        Returns:
            Heatmap verisi:
                - text-id: Sorgu yapılan metin ID
                - most-similar-text-id: En benzer metnin ID'si
                - own-sentences: Kendi metnin cümleleri
                - most-similar-sentences: Benzer metnin cümleleri
                - heatmap: Benzerlik matrisi (2D array)
                
        Raises:
            ITSValidationError: Geçersiz text_id
            ITSConnectionError: Bağlantı hatası
            
        Örnek:
            >>> heatmap = client.get_heatmap(42)
            >>> print(f"En benzer: {heatmap['most-similar-text-id']}")
            >>> for row in heatmap['heatmap']:
            ...     print(row)
        """
        if not isinstance(text_id, int) or text_id < 1:
            raise ITSValidationError("text_id pozitif bir sayı olmalıdır")
        
        params = {
            "id": text_id
        }
        
        try:
            response = self.session.get(
                self.endpoint,
                params=params,
                headers=self.headers,
                timeout=60
            )
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                raise ITSValidationError(f"Metin bulunamadı: {text_id}")
            else:
                raise ITSConnectionError(
                    f"Heatmap alınamadı: {response.status_code}"
                )
                
        except requests.exceptions.Timeout:
            raise ITSTimeoutError("Heatmap alma zaman aşımına uğradı")
        except requests.exceptions.ConnectionError:
            raise ITSConnectionError(f"Sunucuya bağlanılamadı: {self.base_url}")
    
    def delete_text(self, text_id: int) -> Dict[str, Any]:
        """Metin sil
        
        Args:
            text_id: Silinecek metin ID'si
            
        Returns:
            Silme sonucu:
                - status: "success" veya "error"
                - message: İşlem mesajı
                
        Raises:
            ITSValidationError: Geçersiz text_id
            ITSConnectionError: Bağlantı hatası
            
        Örnek:
            >>> result = client.delete_text(42)
            >>> print(result['message'])
        """
        if not isinstance(text_id, int) or text_id < 1:
            raise ITSValidationError("text_id pozitif bir sayı olmalıdır")
        
        data = {"text-id": text_id}
        
        try:
            response = self.session.delete(
                self.endpoint,
                json=data,
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                raise ITSValidationError(f"Metin bulunamadı: {text_id}")
            else:
                raise ITSConnectionError(
                    f"Silme başarısız: {response.status_code}"
                )
                
        except requests.exceptions.Timeout:
            raise ITSTimeoutError("Silme işlemi zaman aşımına uğradı")
        except requests.exceptions.ConnectionError:
            raise ITSConnectionError(f"Sunucuya bağlanılamadı: {self.base_url}")
