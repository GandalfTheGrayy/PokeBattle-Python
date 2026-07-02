import random

class Player:
    def __init__(self, isim):
        self._isim = isim
        self._kartlar = []
        self._skor = 0

    def kart_seç(self):
        return random.choice(self._kartlar)

    def puan_güncelle(self, puan):
        self._skor += puan

    # Getter ve Setter Metotları
    def get_isim(self):
        return self._isim

    def set_isim(self, isim):
        self._isim = isim

    def get_kartlar(self):
        return self._kartlar

    def set_kartlar(self, kartlar):
        self._kartlar = kartlar

    def get_skor(self):
        return self._skor

    def set_skor(self, skor):
        self._skor = skor
