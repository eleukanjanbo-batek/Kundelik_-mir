# 💧 FitTrack Telegram Bot (MVP) 💧

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/Aiogram-3.x-green.svg" alt="Aiogram Version">
  <img src="https://img.shields.io/badge/Database-SQLite3-lightgrey.svg" alt="Database">
</p>

## 🚀 Loyiha Haqida

**FitTrack** — bu foydalanuvchining kunlik suv ichish odatini qulay kuzatib boruvchi Telegram botning boshlang'ich (MVP) versiyasi.
Bu versiya yordamida foydalanuvchi qancha suv ichganini oson ro‘yxatga olishi (log qilishi) va "bugungi holat" ni aniq raqamlarda ko‘rib turishi mumkin.

Kengaytirilgan funksiyalar (maqsadlar qo'yish, eslatmalar, kunlik progress foizlari) kelgusi versiyalarda (post-MVP) jamoa tomonidan qo'shib boriladi. 🚀

---

## 📂 Loyiha Strukturasi (Arxitektura)

Loyiha kodni o‘qish oson va alohida modullarga bo‘lingan holda tuzilgan:

```bash
fittrack_bot/
│
├── bot.py              # Botni ishga tushiradigan asosiy asosiy (point of entry)
├── .env                # Maxfiy ma'lumotlarni saqlash uchun muhit o'zgaruvchilari
├── requirements.txt    # Kerakli Python kutubxonalari ro'yxati
├── .gitignore          # Git uchun ignor qilinadigan fayllar (misol: venv, .db)
│
├── handlers/           # Barcha Telegram bot buyruqlari xendlerlari shu yerda
│   ├── start.py        # /start komandasi logikasi
│   ├── water.py        # 💧 Suv ichish (log qilish) logikasi 
│   ├── stats.py        # 📊 Bugungi holat (statistika) funksiyasi
│   └── __init__.py
│
├── keyboards/          # Foydalanuvchi klaviaturalari (reply va inline)
│   ├── main_menu.py    # Asosiy menyu (ReplyKeyboardMarkup)
│   └── __init__.py
│
└── utils/              # Yordamchi kodlar (misol uchun: MB bilan ishlash)
    ├── db.py           # Database (SQLite) logikasi
    └── __init__.py
```

---

## ⚡️ Dasturni ishga tushirish (O'rnatish)

### 1-qadam: Kutubxonalarni o'rnatish
Sizda **Python (>= 3.10)** o'rnatilgan bo'lishi lozim. Barcha kerakli modullarni o'rnatish uchun quyidagi buyruqni ishlating:

```bash
pip install -r requirements.txt
```

Asosiy kutubxonalar:
* `aiogram` (v3) — Zamonaviy Telegram bot yaratish uchun asinxron kutubxona.
* `python-dotenv` — `.env` konfiguratsiyadan tokenni xavfsiz o‘qish uchun.

### 2-qadam: Tokenni sozlash
Loyihaning asosiy papkasida yangi `.env` faylini yarating va unga botingizning haqiqiy tokenini yozing (token [@BotFather](https://t.me/BotFather) orqali olinadi):

```env
BOT_TOKEN=123456:ABC-DEF-GHI-JKL
```
> ⚠️ **DIQQAT:** Hech qachon o'zingizning aniq tokeningizni GitHub (remote repo) ga push qilmang!

### 3-qadam: Botni ishga tushirish

```bash
python bot.py
```
> **Muhim:** Ma'lumotlar bazasi (`database.db`) o'z-o'zidan birinchi ishga tushish paytida yaratiladi.

---

## 👥 Jamoa (Team) Workflow

Bu loyihani jamoaviy muhitda rivojlantirish uchun barcha qatnashchilar qat'iy Git jarayoniga amal qilishlari kerak:

1. **GitHub orqali repozitoriya klon qilinadi.**
2. **Har bir dasturchi faqat o'z vazifasi uchun alohida shox (branch) ochadi:**
   ```bash
   git checkout -b feature/suv-miqdori
   ```
3. **Kod yozilib, commit qilingach, yuboriladi (push):**
   ```bash
   git add .
   git commit -m "Suv miqdorini kiritish imkoniyati qo'shildi"
   git push origin feature/suv-miqdori
   ```
4. **Master Branch:** Hech bir dasturchi to‘g‘ridan-to‘g‘ri `main` (yoki `master`) ga yozmaydi! O'zgarishlar Pull Request (PR) orqali tasdiqlanib (Code Review), Lead developer(yoki reviewer) tomonidan merge qilinadi.

---
*Ushbu MVP "FitTrack" doirasida sog'lom turmush tarziga e'tibor qaratamiz! Muvaffaqiyatlar!* 🎉
