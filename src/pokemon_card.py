class PokemonCard:
    def __init__(self, isim, hasar_puanı, resim_yolu):
        self._isim = isim
        self._hasar_puanı = hasar_puanı
        self._resim_yolu = resim_yolu

    # Getter ve Setter Metotları
    def get_isim(self):
        return self._isim

    def set_isim(self, isim):
        self._isim = isim

    def get_hasar_puanı(self):
        return self._hasar_puanı

    def set_hasar_puanı(self, hasar_puanı):
        self._hasar_puanı = hasar_puanı

    def get_resim_yolu(self):
        return self._resim_yolu

    def set_resim_yolu(self, resim_yolu):
        self._resim_yolu = resim_yolu
