"""
ITSAdmin - Admin (Yönetici) İşlemleri
=====================================

Toplu işlemler ve sistem yönetimi için kullanılan admin sınıfı.
"""

import requests
import urllib3
import time
from typing import Dict, Any, Optional, List
from .exceptions import ITSConnectionError, ITSValidationError, ITSAuthError, ITSTimeoutError

# SSL uyarılarını kapat
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class ITSAdmin:
    """İntihal Tespit Sistemi - Admin API İstemcisi
    
    Örnek Kullanım:
        >>> admin = ITSAdmin("https://intihal-server.local")
        >>> result = admin.bulk_upload([
        ...     {"content": "Metin 1", "title": "Başlık 1", "author": "Yazar 1"},
        ...     {"content": "Metin 2", "title": "Başlık 2", "author": "Yazar 2"}
        ... ])
        >>> print(f"{result['uploaded-count']} metin yüklendi")
    """
    
    def __init__(self, base_url: str, timeout: int = 300, batch_size: int = 50):
        """ITSAdmin başlatıcı
        
        Args:
            base_url: API sunucu adresi (örn: "https://intihal-server.local")
            timeout: İstek zaman aşımı süresi (saniye)
            batch_size: Toplu işlemlerde batch boyutu (varsayılan: 50)
        """
        self.base_url = base_url.rstrip('/')
        self.endpoint = f"{self.base_url}/server/"
        self.timeout = timeout
        self.batch_size = batch_size
        self.session = requests.Session()
        self.session.verify = False  # Self-signed SSL için
        self.headers = {
            "Content-Type": "application/json",
            "Authorization-Type": "admin"
        }
    
    def bulk_upload(self, texts: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """Toplu metin yükle (otomatik batch işleme)
        
        Eğer metin sayısı batch_size'dan büyükse otomatik olarak batch'lere böler.
        
        Args:
            texts: Yüklenecek metinler listesi. Her eleman:
                - content: Metin içeriği
                - title: Başlık
                - author: Yazar adı
                
        Returns:
            Tüm yüklenen metinlerin sonuçlarını içeren liste:
                - textid veya text-id: Atanan metin ID'si
                - date: Yükleme tarihi
                - status: İşlem durumu
                - (diğer API yanıt alanları)
                
        Raises:
            ITSValidationError: Geçersiz veri
            ITSAuthError: Yetkilendirme hatası
            ITSConnectionError: Bağlantı hatası
            
        Örnek:
            >>> texts = [
            ...     {"content": "Metin 1", "title": "Başlık 1", "author": "Yazar 1"},
            ...     {"content": "Metin 2", "title": "Başlık 2", "author": "Yazar 2"}
            ... ]
            >>> result = admin.bulk_upload(texts)
            >>> print(f"Yüklenen: {len(result)} metin")
        """
        # Validasyon
        if not texts or not isinstance(texts, list):
            raise ITSValidationError("texts boş olmayan bir liste olmalıdır")
        
        if len(texts) > 10000:
            raise ITSValidationError("Maksimum 10000 metin yüklenebilir")
        
        for i, text in enumerate(texts):
            if not isinstance(text, dict):
                raise ITSValidationError(f"texts[{i}] bir dictionary olmalıdır")
            
            required_keys = ["content", "title", "author"]
            missing = [k for k in required_keys if k not in text]
            if missing:
                raise ITSValidationError(
                    f"texts[{i}] eksik alanlar: {', '.join(missing)}"
                )
            
            if not text["content"].strip():
                raise ITSValidationError(f"texts[{i}] content boş olamaz")
        
        # API formatına dönüştür (base-text-content field adı)
        api_texts = []
        for text in texts:
            api_texts.append({
                "base-text-content": text["content"],
                "title": text["title"],
                "author": text["author"]
            })
        
        # Batch işleme gerekli mi?
        if len(api_texts) <= self.batch_size:
            # Tek batch, direkt gönder
            return self._upload_batch(api_texts)
        else:
            # Çoklu batch işleme
            return self._upload_with_batches(api_texts)
    
    def _upload_batch(self, api_texts: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """Tek batch yükleme işlemi
        
        Args:
            api_texts: API formatında metin listesi
            
        Returns:
            API yanıtı (liste)
        """
        try:
            response = self.session.post(
                self.endpoint,
                json=api_texts,
                headers=self.headers,
                timeout=self.timeout
            )
            
            if response.status_code == 200:
                result = response.json()
                # text-id normalizasyonu
                if isinstance(result, list):
                    for item in result:
                        if 'textid' in item and 'text-id' not in item:
                            item['text-id'] = item['textid']
                return result
            elif response.status_code == 401:
                raise ITSAuthError("Admin yetkilendirme hatası")
            elif response.status_code == 403:
                raise ITSAuthError("Admin yetkisi gerekli")
            else:
                raise ITSConnectionError(
                    f"Yükleme başarısız: {response.status_code} - {response.text[:200]}"
                )
                
        except requests.exceptions.Timeout:
            raise ITSTimeoutError(f"Yükleme {self.timeout} saniye içinde tamamlanamadı")
        except requests.exceptions.ConnectionError:
            raise ITSConnectionError(f"Sunucuya bağlanılamadı: {self.base_url}")
        except Exception as e:
            if isinstance(e, (ITSValidationError, ITSAuthError, ITSConnectionError, ITSTimeoutError)):
                raise
            raise ITSConnectionError(f"Beklenmeyen hata: {str(e)}")
    
    def _upload_with_batches(self, api_texts: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """Çoklu batch yükleme işlemi
        
        Args:
            api_texts: API formatında metin listesi
            
        Returns:
            Tüm batch'lerin birleştirilmiş sonuçları
        """
        all_results = []
        total_batches = (len(api_texts) + self.batch_size - 1) // self.batch_size
        
        for batch_num in range(0, len(api_texts), self.batch_size):
            batch_data = api_texts[batch_num:batch_num + self.batch_size]
            current_batch = (batch_num // self.batch_size) + 1
            
            # Batch yükle
            batch_results = self._upload_batch(batch_data)
            all_results.extend(batch_results)
            
            # Batch'ler arası kısa bekleme (rate limiting için)
            if current_batch < total_batches:
                time.sleep(1)
        
        return all_results
    
    def bulk_delete(self, text_ids: List[int]) -> List[Dict[str, Any]]:
        """Toplu metin silme (otomatik batch işleme)
        
        Eğer ID sayısı batch_size'dan büyükse otomatik olarak batch'lere böler.
        
        Args:
            text_ids: Silinecek metin ID'leri listesi
            
        Returns:
            Tüm silinen metinlerin sonuçlarını içeren liste:
                - text-id: Silinen metin ID'si
                - status: İşlem durumu ("succesfull" veya "fail")
                - deleted-vectors: Silinen vektör sayısı
                - deleted-connection: Silinen bağlantı sayısı
                - error: Hata mesajı (varsa)
                
        Raises:
            ITSValidationError: Geçersiz ID listesi
            ITSAuthError: Yetkilendirme hatası
            ITSConnectionError: Bağlantı hatası
            
        Örnek:
            >>> result = admin.bulk_delete([1, 2, 3, 4, 5])
            >>> successful = sum(1 for r in result if r['status'] == 'succesfull')
            >>> print(f"{successful} metin silindi")
        """
        # Validasyon
        if not text_ids or not isinstance(text_ids, list):
            raise ITSValidationError("text_ids boş olmayan bir liste olmalıdır")
        
        if len(text_ids) > 10000:
            raise ITSValidationError("Maksimum 10000 metin silinebilir")
        
        for i, tid in enumerate(text_ids):
            if not isinstance(tid, int) or tid < 1:
                raise ITSValidationError(
                    f"text_ids[{i}] pozitif bir sayı olmalıdır"
                )
        
        # Batch işleme gerekli mi?
        if len(text_ids) <= self.batch_size:
            # Tek batch, direkt gönder
            return self._delete_batch(text_ids)
        else:
            # Çoklu batch işleme
            return self._delete_with_batches(text_ids)
    
    def _delete_batch(self, text_ids: List[int]) -> List[Dict[str, Any]]:
        """Tek batch silme işlemi
        
        Args:
            text_ids: Silinecek ID listesi
            
        Returns:
            API yanıtı (liste)
        """
        # API formatı: [{"text-id": id1}, {"text-id": id2}, ...]
        data = [{"text-id": tid} for tid in text_ids]
        
        try:
            response = self.session.delete(
                self.endpoint,
                json=data,
                headers=self.headers,
                timeout=self.timeout
            )
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 401:
                raise ITSAuthError("Admin yetkilendirme hatası")
            elif response.status_code == 403:
                raise ITSAuthError("Admin yetkisi gerekli")
            else:
                raise ITSConnectionError(
                    f"Silme başarısız: {response.status_code}"
                )
                
        except requests.exceptions.Timeout:
            raise ITSTimeoutError("Silme işlemi zaman aşımına uğradı")
        except requests.exceptions.ConnectionError:
            raise ITSConnectionError(f"Sunucuya bağlanılamadı: {self.base_url}")
        except Exception as e:
            if isinstance(e, (ITSValidationError, ITSAuthError, ITSConnectionError, ITSTimeoutError)):
                raise
            raise ITSConnectionError(f"Beklenmeyen hata: {str(e)}")
    
    def _delete_with_batches(self, text_ids: List[int]) -> List[Dict[str, Any]]:
        """Çoklu batch silme işlemi
        
        Args:
            text_ids: Silinecek ID listesi
            
        Returns:
            Tüm batch'lerin birleştirilmiş sonuçları
        """
        all_results = []
        total_batches = (len(text_ids) + self.batch_size - 1) // self.batch_size
        
        for batch_num in range(0, len(text_ids), self.batch_size):
            batch_ids = text_ids[batch_num:batch_num + self.batch_size]
            current_batch = (batch_num // self.batch_size) + 1
            
            # Batch sil
            batch_results = self._delete_batch(batch_ids)
            all_results.extend(batch_results)
            
            # Batch'ler arası kısa bekleme (rate limiting için)
            if current_batch < total_batches:
                time.sleep(1)
        
        return all_results
    
    def get_stats(self) -> Dict[str, Any]:
        """Sistem istatistiklerini al
        
        Returns:
            İstatistik bilgileri:
                - total-texts: Toplam metin sayısı
                - total-vectors: Toplam vektör sayısı
                - total-connections: Toplam bağlantı sayısı
                - database-size: Veritabanı boyutu
                - average-similarity: Ortalama benzerlik
                
        Raises:
            ITSAuthError: Yetkilendirme hatası
            ITSConnectionError: Bağlantı hatası
            
        Örnek:
            >>> stats = admin.get_stats()
            >>> print(f"Toplam metin: {stats['total-texts']}")
            >>> print(f"Veritabanı: {stats['database-size']}")
        """
        params = {"type": "stats"}
        
        try:
            response = self.session.get(
                self.endpoint,
                params=params,
                headers=self.headers,
                timeout=60
            )
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 401:
                raise ITSAuthError("Admin yetkilendirme hatası")
            elif response.status_code == 403:
                raise ITSAuthError("Admin yetkisi gerekli")
            else:
                raise ITSConnectionError(
                    f"İstatistik alınamadı: {response.status_code}"
                )
                
        except requests.exceptions.Timeout:
            raise ITSTimeoutError("İstatistik sorgusu zaman aşımına uğradı")
        except requests.exceptions.ConnectionError:
            raise ITSConnectionError(f"Sunucuya bağlanılamadı: {self.base_url}")
    
    def get_logs(self, limit: int = 100) -> Dict[str, Any]:
        """Sistem loglarını al
        
        Args:
            limit: Maksimum log sayısı (varsayılan: 100)
            
        Returns:
            Log kayıtları:
                - logs: Log listesi
                - count: Log sayısı
                
        Raises:
            ITSValidationError: Geçersiz limit değeri
            ITSAuthError: Yetkilendirme hatası
            ITSConnectionError: Bağlantı hatası
            
        Örnek:
            >>> logs = admin.get_logs(limit=50)
            >>> for log in logs['logs']:
            ...     print(f"{log['timestamp']}: {log['message']}")
        """
        if not isinstance(limit, int) or limit < 1 or limit > 10000:
            raise ITSValidationError("limit 1-10000 arasında olmalıdır")
        
        params = {
            "type": "logs",
            "limit": limit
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
            elif response.status_code == 401:
                raise ITSAuthError("Admin yetkilendirme hatası")
            elif response.status_code == 403:
                raise ITSAuthError("Admin yetkisi gerekli")
            else:
                raise ITSConnectionError(
                    f"Log alınamadı: {response.status_code}"
                )
                
        except requests.exceptions.Timeout:
            raise ITSTimeoutError("Log sorgusu zaman aşımına uğradı")
        except requests.exceptions.ConnectionError:
            raise ITSConnectionError(f"Sunucuya bağlanılamadı: {self.base_url}")
    
    def get_text_info(self, text_id: int) -> Dict[str, Any]:
        """Metin detay bilgilerini al
        
        Args:
            text_id: Sorgulanacak metin ID'si
            
        Returns:
            Metin bilgileri:
                - text-id: Metin ID
                - title: Başlık
                - author: Yazar
                - content: İçerik
                - upload-date: Yükleme tarihi
                - sentence-count: Cümle sayısı
                - connections: Bağlantı sayısı
                
        Raises:
            ITSValidationError: Geçersiz text_id
            ITSAuthError: Yetkilendirme hatası
            ITSConnectionError: Bağlantı hatası
            
        Örnek:
            >>> info = admin.get_text_info(42)
            >>> print(f"Başlık: {info['title']}")
            >>> print(f"Yazar: {info['author']}")
            >>> print(f"Tarih: {info['upload-date']}")
        """
        if not isinstance(text_id, int) or text_id < 1:
            raise ITSValidationError("text_id pozitif bir sayı olmalıdır")
        
        params = {
            "type": "text-info",
            "text-id": text_id
        }
        
        try:
            response = self.session.get(
                self.endpoint,
                params=params,
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                raise ITSValidationError(f"Metin bulunamadı: {text_id}")
            elif response.status_code == 401:
                raise ITSAuthError("Admin yetkilendirme hatası")
            elif response.status_code == 403:
                raise ITSAuthError("Admin yetkisi gerekli")
            else:
                raise ITSConnectionError(
                    f"Metin bilgisi alınamadı: {response.status_code}"
                )
                
        except requests.exceptions.Timeout:
            raise ITSTimeoutError("Metin sorgusu zaman aşımına uğradı")
        except requests.exceptions.ConnectionError:
            raise ITSConnectionError(f"Sunucuya bağlanılamadı: {self.base_url}")
