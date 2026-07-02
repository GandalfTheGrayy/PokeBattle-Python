# PokeBattle-Python — 2D Pokémon Card Game

[![Python Version](https://img.shields.io/badge/Python-v3.10+-blue.svg)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange.svg)](https://docs.python.org/3/library/tkinter.html)
[![Pillow](https://img.shields.io/badge/Image--Rendering-PIL%20%2F%20Pillow-yellow.svg)](https://python-pillow.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

An interactive 2D **Pokémon Card Game** built with **Python**, **Tkinter**, and **Pillow (PIL)** for dynamic image rendering. The application features card deck shuffling logic, point-based match score tracking, custom board frames (Player cards, Computer cards, Center battle cards), and supports both interactive **Player vs. Computer** battles and simulated **Computer vs. Computer** game modes.

**Python**, **Tkinter** ve görsel işleme için **Pillow (PIL)** kütüphanesi kullanılarak geliştirilmiş, etkileşimli bir 2D **Pokemon Kart Savaşı** oyunudur. Kart destesi karıştırma algoritmaları, tur puanı hesaplayıcıları ve özelleştirilmiş oyun alanları barındıran masaüstü uygulaması; hem **Oyuncu vs Bilgisayar** mücadelesini hem de otomatik **Bilgisayar vs Bilgisayar** simülasyon modlarını destekler.

---

## 📋 Table of Contents / İçindekiler
- [Features / Özellikler](#-features--ozellikler)
- [Tech Stack / Teknolojiler](#%EF%B8%8F-tech-stack--teknolojiler)
- [Project Directory Structure / Klasör Yapısı](#-project-directory-structure--klasor-yapisi)
- [Game Mechanics & Rules / Oyun Mekanikleri ve Kurallar](#-game-mechanics--rules--oyun-mekanikleri-ve-kurallar)
- [Getting Started / Kurulum ve Çalıştırma](#-getting-started--kurulum-ve-calistirma)

---

## 🌟 Features / Özellikler

### 🇬🇧 English
* **Interactive Player Battles:** Play directly against an AI opponent by choosing cards from your active hand.
* **Computer vs. Computer Simulation:** Watch the AI test strategy configurations against another computer player automatically.
* **Dynamic Image Scaling:** Uses Pillow to dynamically resize and fit Pokémon card graphics (`images/`) inside responsive Tkinter widgets.
* **Full-Screen Immersion:** Runs on borderless fullscreen layout modes with keyboard safety bounds.
* **Deck Tracker:** Monitors remaining deck pools, center board slots, and updates scoreboard registers in real-time.

### 🇹🇷 Türkçe
* **Etkileşimli Kart Savaşları:** Aktif elinizden kartları seçerek yapay zekaya karşı doğrudan oynama imkanı.
* **Otomatik Simülasyon:** İki yapay zeka oyuncusunun kendi aralarında kart eşleşme stratejilerini test ettiği simülasyon modu.
* **Dinamik Görsel Ölçekleme:** Pillow (PIL) kullanarak kart görsellerini (`images/`) ekran çözünürlüğüne uygun şekilde yeniden boyutlandırma.
* **Tam Ekran Desteği:** Kenarlıksız tam ekran (fullscreen) görünümü ile oyun odaklı arayüz tasarımı.
* **Deste ve Skor Takibi:** Kalan kart adetlerini, masanın ortasındaki aktif kartları ve skorboard panellerini anlık güncelleyen izleyici panel.

---

## 🛠️ Tech Stack / Teknolojiler

* **Language:** Python (v3.10 or higher)
* **GUI Engine:** Tkinter (Python standard GUI)
* **Image Processing:** Pillow (PIL) for JPG renders
* **Path Utilities:** `os` for local asset retrieval

---

## 🏗️ Project Directory Structure / Klasör Yapısı

```
pokemon_card_game/
├── .gitignore                  # Ignores Python build artifacts
├── README.md                   # Premium bilingual documentation
│
├── images/                     # Pokémon card design files and background templates
│   ├── 10.jpg - 100.jpg        # Scaled card assets
│   ├── arka.jpg                # Back side card texture
│   └── arkaplan.jpg            # Main layout background design
│
└── src/                        # Core Python Application Code
    ├── main.py                 # Application bootstrapper
    ├── ui.py                   # Tkinter frames coordinator and Pillow canvas drawer
    ├── game.py                 # Rules engine, turn management, and scoring registers
    ├── player.py               # Player profile representations
    └── pokemon_card.py         # Mapped values for individual cards
```

---

## 🚀 Getting Started / Kurulum ve Çalıştırma

### Prerequisites / Gereksinimler
* Python 3.10 or higher installed.
* Pillow library installed.

### Step 1: Install Dependencies / Kütüphaneleri Yükleyin
Install the Pillow library using pip:
```bash
pip install Pillow
```

### Step 2: Launch the Game / Oyunu Çalıştırın
Go into the `src/` directory and execute the bootstrapper script:
```bash
cd src
python main.py
```

---
Developed by **[GandalfTheGrayy](https://github.com/GandalfTheGrayy)**. Licensed under MIT.
