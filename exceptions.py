"""
itsLib Exception Classes
=========================

Özel exception sınıfları
"""


class ITSException(Exception):
    """Ana ITS exception sınıfı"""
    pass


class ITSConnectionError(ITSException):
    """Bağlantı hatası"""
    def __init__(self, message="Sunucuya bağlanılamadı"):
        self.message = message
        super().__init__(self.message)


class ITSValidationError(ITSException):
    """Veri doğrulama hatası"""
    def __init__(self, message="Geçersiz veri"):
        self.message = message
        super().__init__(self.message)


class ITSAuthError(ITSException):
    """Yetkilendirme hatası"""
    def __init__(self, message="Yetkilendirme başarısız"):
        self.message = message
        super().__init__(self.message)


class ITSTimeoutError(ITSException):
    """Zaman aşımı hatası"""
    def __init__(self, message="İstek zaman aşımına uğradı"):
        self.message = message
        super().__init__(self.message)
