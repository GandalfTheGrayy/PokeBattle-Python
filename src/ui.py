import tkinter as tk
from tkinter import messagebox
from game import Game  
from PIL import Image, ImageTk
import os

class PokemonCardGameUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Pokemon Kart Oyunu")
        self.root.geometry("800x600")  
        self.root.attributes('-fullscreen', True)
        self.game = Game()
        self.selected_card = None
        self.computer_selected_card = None
        self.show_all_cards = False
        self.card_back_image_path = os.path.join(os.path.dirname(__file__), '..', 'images', 'arka.jpg')
        self.background_image_path = os.path.join(os.path.dirname(__file__), '..', 'images', 'arkaplan.jpg')
        self.setup_ui()

    def setup_ui(self):
        
        self.background_image = Image.open(self.background_image_path)
        self.background_image = ImageTk.PhotoImage(self.background_image)
        self.background_label = tk.Label(self.root, image=self.background_image)
        self.background_label.place(relwidth=1, relheight=1)

        self.player_frame = tk.Frame(self.root, bg='white')
        self.player_frame.pack(side=tk.LEFT, padx=10, pady=10)

        self.computer_frame = tk.Frame(self.root, bg='white')
        self.computer_frame.pack(side=tk.RIGHT, padx=10, pady=10)

        self.deck_frame = tk.Frame(self.root, bg='white')
        self.deck_frame.pack(side=tk.BOTTOM, pady=10)

        self.info_frame = tk.Frame(self.root, bg='white')
        self.info_frame.pack(side=tk.TOP, pady=10)

        self.center_frame = tk.Frame(self.root, bg='white')
        self.center_frame.pack(pady=20)

        self.player_label = tk.Label(self.player_frame, text="Oyuncu Kartları")
        self.player_label.pack()

        self.player_cards = []
        for i in range(3):
            button = tk.Button(self.player_frame, command=lambda i=i: self.select_card(i))
            button.pack(side=tk.LEFT)
            self.player_cards.append(button)

        self.computer_label = tk.Label(self.computer_frame, text="Bilgisayar Kartları")
        self.computer_label.pack()

        self.computer_cards = []
        for i in range(3):
            label = tk.Label(self.computer_frame)
            label.pack(side=tk.LEFT)
            self.computer_cards.append(label)

        self.deck_label = tk.Label(self.deck_frame, text="Orta Kartlar")
        self.deck_label.pack()

        self.deck_cards = []
        for i in range(4):
            label = tk.Label(self.deck_frame)
            label.pack(side=tk.LEFT)
            self.deck_cards.append(label)

        self.start_button = tk.Button(self.root, text="Oyunu Başlat", command=self.start_game)
        self.start_button.pack(pady=10)

        self.computer_vs_computer_button = tk.Button(self.root, text="Bilgisayar vs Bilgisayar", command=self.start_computer_vs_computer)
        self.computer_vs_computer_button.pack(pady=10)

        self.show_all_cards_button = tk.Button(self.root, text="Tüm Kartları Göster", command=self.show_all_cards_toggle)
        self.show_all_cards_button.pack(pady=10)

        self.player_score_label = tk.Label(self.info_frame, text="Oyuncu Puanı: 0")
        self.player_score_label.pack(side=tk.LEFT, padx=10)

        self.computer_score_label = tk.Label(self.info_frame, text="Bilgisayar Puanı: 0")
        self.computer_score_label.pack(side=tk.LEFT, padx=10)

        self.player_center_card_label = tk.Label(self.center_frame, text="Oyuncu Kartı")
        self.player_center_card_label.pack(side=tk.LEFT, padx=20)

        self.computer_center_card_label = tk.Label(self.center_frame, text="Bilgisayar Kartı")
        self.computer_center_card_label.pack(side=tk.RIGHT, padx=20)

        self.player_center_card = tk.Label(self.center_frame)
        self.player_center_card.pack(side=tk.LEFT, padx=20)

        self.computer_center_card = tk.Label(self.center_frame)
        self.computer_center_card.pack(side=tk.RIGHT, padx=20)

    def start_game(self):
        self.game = Game() 
        self.selected_card = None
        self.computer_selected_card = None
        self.show_all_cards = False
        self.update_labels(player_label="Oyuncu Kartları", computer_label="Bilgisayar Kartları")
        self.game.kart_dağıt()
        self.update_ui()

    def select_card(self, index):
        self.selected_card = self.game._oyuncu.get_kartlar()[index]
        self.play_round()

    def play_round(self):
        if self.selected_card is None:
            return

        self.computer_selected_card = self.game._bilgisayar.kart_seç()
        self.show_back_center_cards()

        self.root.after(1000, self.reveal_center_cards)

    def reveal_center_cards(self):
        self.update_center_cards(self.selected_card, self.computer_selected_card)
        self.root.after(1000, self.show_result)

    def show_result(self):
        if self.selected_card.get_hasar_puanı() > self.computer_selected_card.get_hasar_puanı():
            self.game._oyuncu.puan_güncelle(5)
            messagebox.showinfo("Sonuç", "Oyuncu kazandı!")
        elif self.selected_card.get_hasar_puanı() < self.computer_selected_card.get_hasar_puanı():
            self.game._bilgisayar.puan_güncelle(5)
            messagebox.showinfo("Sonuç", "Bilgisayar kazandı!")
        else:
            messagebox.showinfo("Sonuç", "Berabere!")

        self.game._oyuncu.get_kartlar().remove(self.selected_card)
        self.game._bilgisayar.get_kartlar().remove(self.computer_selected_card)

        self.distribute_remaining_cards()

        self.selected_card = None
        self.computer_selected_card = None
        self.update_ui()

        if len(self.game._oyuncu.get_kartlar()) + len(self.game._bilgisayar.get_kartlar()) == 0:
            self.end_game()

    def distribute_remaining_cards(self):
        if len(self.game._ortadaki_kartlar) > 0:
            if len(self.game._oyuncu.get_kartlar()) < 3:
                self.game._oyuncu.get_kartlar().append(self.game._ortadaki_kartlar.pop())
            if len(self.game._bilgisayar.get_kartlar()) < 3:
                self.game._bilgisayar.get_kartlar().append(self.game._ortadaki_kartlar.pop())

    def end_game(self):
        if self.game._oyuncu.get_skor() > self.game._bilgisayar.get_skor():
            messagebox.showinfo("Oyun Bitti", "Oyuncu kazandı!")
        elif self.game._oyuncu.get_skor() < self.game._bilgisayar.get_skor():
            messagebox.showinfo("Oyun Bitti", "Bilgisayar kazandı!")
        else:
            messagebox.showinfo("Oyun Bitti", "Oyun berabere!")

        self.update_scores()

    def update_ui(self):
        for i, card in enumerate(self.game._oyuncu.get_kartlar()):
            img = Image.open(card.get_resim_yolu())
            img = img.resize((100, 150))
            img = ImageTk.PhotoImage(img)
            self.player_cards[i].configure(image=img, text=card.get_hasar_puanı(), compound='bottom', state=tk.NORMAL)
            self.player_cards[i].image = img

        for i in range(len(self.game._oyuncu.get_kartlar()), 3):
            self.player_cards[i].configure(image='', text='', state=tk.DISABLED)

        if self.show_all_cards:
            for i, card in enumerate(self.game._bilgisayar.get_kartlar()):
                img = Image.open(card.get_resim_yolu())
                img = img.resize((100, 150))
                img = ImageTk.PhotoImage(img)
                self.computer_cards[i].configure(image=img, text=card.get_hasar_puanı(), compound='bottom')
                self.computer_cards[i].image = img
        else:
            back_img = Image.open(self.card_back_image_path)
            back_img = back_img.resize((100, 150))
            back_img = ImageTk.PhotoImage(back_img)
            for i in range(len(self.game._bilgisayar.get_kartlar())):
                self.computer_cards[i].configure(image=back_img, text='', compound='bottom')
                self.computer_cards[i].image = back_img

        for i in range(len(self.game._bilgisayar.get_kartlar()), 3):
            self.computer_cards[i].configure(image='', text='')

        if self.show_all_cards:
            for i, card in enumerate(self.game._ortadaki_kartlar):
                img = Image.open(card.get_resim_yolu())
                img = img.resize((100, 150))
                img = ImageTk.PhotoImage(img)
                self.deck_cards[i].configure(image=img, text=card.get_hasar_puanı(), compound='bottom')
                self.deck_cards[i].image = img
        else:
            back_img = Image.open(self.card_back_image_path)
            back_img = back_img.resize((100, 150))
            back_img = ImageTk.PhotoImage(back_img)
            for i in range(len(self.game._ortadaki_kartlar)):
                self.deck_cards[i].configure(image=back_img, text='', compound='bottom')
                self.deck_cards[i].image = back_img

        for i in range(len(self.game._ortadaki_kartlar), 4):
            self.deck_cards[i].configure(image='', text='')

        self.update_scores()
        self.update_center_cards(None, None)

    def update_scores(self):
        self.player_score_label.config(text=f"Oyuncu Puanı: {self.game._oyuncu.get_skor()}")
        self.computer_score_label.config(text=f"Bilgisayar Puanı: {self.game._bilgisayar.get_skor()}")

    def update_center_cards(self, player_card, computer_card):
        if player_card:
            img = Image.open(player_card.get_resim_yolu())
            img = img.resize((100, 150))
            img = ImageTk.PhotoImage(img)
            self.player_center_card.configure(image=img, text=player_card.get_hasar_puanı(), compound='bottom')
            self.player_center_card.image = img
        else:
            self.player_center_card.configure(image='', text='')

        if computer_card:
            img = Image.open(computer_card.get_resim_yolu())
            img = img.resize((100, 150))
            img = ImageTk.PhotoImage(img)
            self.computer_center_card.configure(image=img, text=computer_card.get_hasar_puanı(), compound='bottom')
            self.computer_center_card.image = img
        else:
            self.computer_center_card.configure(image='', text='')

    def show_back_center_cards(self):
        back_img = Image.open(self.card_back_image_path)
        back_img = back_img.resize((100, 150))
        back_img = ImageTk.PhotoImage(back_img)
        self.player_center_card.configure(image=back_img, text='', compound='bottom')
        self.computer_center_card.configure(image=back_img, text='', compound='bottom')
        self.player_center_card.image = back_img
        self.computer_center_card.image = back_img

    def show_all_cards_toggle(self):
        self.show_all_cards = not self.show_all_cards
        self.update_ui()

    def start_computer_vs_computer(self):
        self.game = Game()  # Reset the game
        self.show_all_cards = False
        self.update_labels(player_label="Bilgisayar 1 Kartları", computer_label="Bilgisayar 2 Kartları")
        self.game.kart_dağıt()
        self.computer_vs_computer_round()

    def computer_vs_computer_round(self):
        if len(self.game._oyuncu.get_kartlar()) == 0 and len(self.game._bilgisayar.get_kartlar()) == 0 and len(self.game._ortadaki_kartlar) == 0:
            self.end_game()
            return

        self.selected_card = self.game._oyuncu.get_kartlar()[0]
        self.computer_selected_card = self.game._bilgisayar.get_kartlar()[0]
        self.show_back_center_cards()

        self.root.after(1000, self.reveal_computer_vs_computer_cards)

    def reveal_computer_vs_computer_cards(self):
        self.update_center_cards(self.selected_card, self.computer_selected_card)
        self.root.after(1000, self.show_computer_vs_computer_result)

    def show_computer_vs_computer_result(self):
        if self.selected_card.get_hasar_puanı() > self.computer_selected_card.get_hasar_puanı():
            self.game._oyuncu.puan_güncelle(5)  # Using oyuncu to represent first computer
        elif self.selected_card.get_hasar_puanı() < self.computer_selected_card.get_hasar_puanı():
            self.game._bilgisayar.puan_güncelle(5)

        self.game._oyuncu.get_kartlar().remove(self.selected_card)
        self.game._bilgisayar.get_kartlar().remove(self.computer_selected_card)

        self.distribute_remaining_cards_computer_vs_computer()

        self.selected_card = None
        self.computer_selected_card = None
        self.update_ui()

        if len(self.game._oyuncu.get_kartlar()) == 0 and len(self.game._bilgisayar.get_kartlar()) == 0:
            self.end_game()
        else:
            self.root.after(1000, self.computer_vs_computer_round)

    def distribute_remaining_cards_computer_vs_computer(self):
        if len(self.game._ortadaki_kartlar) > 0:
            if len(self.game._oyuncu.get_kartlar()) < 3:
                self.game._oyuncu.get_kartlar().append(self.game._ortadaki_kartlar.pop())
            if len(self.game._bilgisayar.get_kartlar()) < 3:
                self.game._bilgisayar.get_kartlar().append(self.game._ortadaki_kartlar.pop())

    def update_labels(self, player_label, computer_label):
        self.player_label.config(text=player_label)
        self.computer_label.config(text=computer_label)
        self.player_center_card_label.config(text=player_label.split()[0] + " Kartı")
        self.computer_center_card_label.config(text=computer_label.split()[0] + " Kartı")

if __name__ == "__main__":
    root = tk.Tk()
    app = PokemonCardGameUI(root)
    root.mainloop()
