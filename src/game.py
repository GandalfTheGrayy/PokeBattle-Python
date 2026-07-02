from player import Player
from pokemon_card import PokemonCard
import random
import os

class Game:
    def __init__(self):
        self._oyuncu = Player("Kullanıcı")
        self._bilgisayar = Player("Bilgisayar")
        self._deste = self.deste_olustur()
        self._ortadaki_kartlar = []

    def deste_olustur(self):
        base_path = os.path.join(os.path.dirname(__file__), '..', 'images')
        kartlar = [
            PokemonCard("Pokemon 10", 10, os.path.join(base_path, "10.jpg")),
            PokemonCard("Pokemon 20", 20, os.path.join(base_path, "20.jpg")),
            PokemonCard("Pokemon 30", 30, os.path.join(base_path, "30.jpg")),
            PokemonCard("Pokemon 40", 40, os.path.join(base_path, "40.jpg")),
            PokemonCard("Pokemon 50", 50, os.path.join(base_path, "50.jpg")),
            PokemonCard("Pokemon 60", 60, os.path.join(base_path, "60.jpg")),
            PokemonCard("Pokemon 70", 70, os.path.join(base_path, "70.jpg")),
            PokemonCard("Pokemon 80", 80, os.path.join(base_path, "80.jpg")),
            PokemonCard("Pokemon 90", 90, os.path.join(base_path, "90.jpg")),
            PokemonCard("Pokemon 100", 100, os.path.join(base_path, "100.jpg")),
        ]
        return kartlar

    def kart_dağıt(self):
        random.shuffle(self._deste)
        self._oyuncu.set_kartlar(self._deste[:3])
        self._bilgisayar.set_kartlar(self._deste[3:6])
        self._ortadaki_kartlar = self._deste[6:]

    def oyun_baslat(self):
        self.kart_dağıt()
        while len(self._oyuncu.get_kartlar()) > 0 and len(self._bilgisayar.get_kartlar()) > 0:
            oyuncu_kartı = self._oyuncu.kart_seç()
            bilgisayar_kartı = self._bilgisayar.kart_seç()
            print(f"{oyuncu_kartı.get_isim()} vs {bilgisayar_kartı.get_isim()}")
            if oyuncu_kartı.get_hasar_puanı() > bilgisayar_kartı.get_hasar_puanı():
                self._oyuncu.puan_güncelle(5)
            elif oyuncu_kartı.get_hasar_puanı() < bilgisayar_kartı.get_hasar_puanı():
                self._bilgisayar.puan_güncelle(5)
            self._oyuncu.get_kartlar().remove(oyuncu_kartı)
            self._bilgisayar.get_kartlar().remove(bilgisayar_kartı)
            if len(self._ortadaki_kartlar) > 0:
                self._oyuncu.get_kartlar().append(self._ortadaki_kartlar.pop())
                self._bilgisayar.get_kartlar().append(self._ortadaki_kartlar.pop())

        if self._oyuncu.get_skor() > self._bilgisayar.get_skor():
            print("Kullanıcı kazandı!")
        elif self._oyuncu.get_skor() < self._bilgisayar.get_skor():
            print("Bilgisayar kazandı!")
        else:
            print("Oyun berabere!")
