# Blogy - O'zbek Blog Sayt

## Tavsifi
Blogy - Django frameworki asosida yaratilgan professionalni blog platformasi. Dastur O'zbek tiliga to'liq tarjima qilindi.

## Xususiyatlari
- ✅ **Bloglar** - Admin paneldan bloglar yaratish va tahrirlash
- ✅ **Kategoriyalar** - Bloglarni bo'lim asosida tashkil etish
- ✅ **O'zbek tili** - Butun sayt O'zbek tiliga tarjima qilindi
- ✅ **Dinamik kontenti** - Kategoriyalar faqat bloglar bo'lganda ko'rsatiladi
- ✅ **Admin Panel** - Django admin paneli orqali to'liq boshqaruv

## O'rnatish

### 1. Python environment yaratish
```bash
python -m venv venv
venv\Scripts\activate  # Windows uchun
```

### 2. Requirements o'rnatish
```bash
pip install django
```

### 3. Migration qilish
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Superuser yaratish (Admin Panel)
```bash
python manage.py createsuperuser
```
Buning uchun:
- Username kiriting (masalan: admin)
- Email kiriting
- Parol kiriting (2 marta tasdiqlay!)

### 5. Server ishga tushirish
```bash
python manage.py runserver
```

## Admin Panel
1. Brauzer orqali `http://127.0.0.1:8000/admin/` ga kiring
2. Superuser username va parol bilan kiring
3. **Blog**, **Kategoriya** va **Foydalanuvchi** yaratishingiz mumkin

## Fayllar Tarkibi
```
templates/
├── base.html          # Asosiy shablon (O'zbekcha)
├── index.html         # Bosh sahifa (Bloglar listasi)
├── single.html        # Bitta blog ko'rinishi
├── about.html         # Biz haqida sahifasi
├── contact.html       # Biz bilan bog'lanish
└── category.html      # Kategoriya sahifasi

apps/
├── models.py          # Database modellar
├── views.py           # Ko'rinish (Views)
├── admin.py           # Admin panel sozlamasi
└── urls.py            # URL routes
```

## Blog Yaratish

### 1. Kategoriya yaratish
1. Admin panelga kiring
2. **Kategoriyalar** → **Yangi kategoriya qo'shish**
3. Kategoriya nomini kiriting (masalan: "Texnologiya")
4. Saqlash

### 2. Blog yaratish
1. Admin panelga kiring
2. **Bloglar** → **Yangi blog qo'shish**
3. Quyidagi ma'lumotlarni to'ldiring:
   - **Nomi**: Blog sarlavhasi
   - **Kategoriya**: Quyadagi listdan tanlang
   - **Qisqa Tavsifi**: 1-2 qatorli tavsif
   - **Tavsifi**: To'liq maqola
   - **Rasm URL**: Rasm havolasi
   - **Muallif**: Foydalanuvchi tanlang

### 3. Blogni ko'rish
1. Saytning bosh sahifasiga kiring
2. Barcha bloglar listasi ko'rsatiladi
3. Blog ustiga chirt qilib o'qishingiz mumkin

## Bilim Markazilar

### Modellari

#### Blog Model
```python
- title: Blog sarlavhasi
- category_id: Kategoriya
- short_description: Qisqa tavsif
- description: To'liq tavsif
- author: Muallif
- image: Rasm
- created_at: Yaratilgan vaqti
```

#### Kategoriya Model
```python
- title: Kategoriya nomi
- image: Kategoriya rasmi
- slug: URL identifikatori
```

## Xatolar Hal Qilish

### "Blog model does not exist" xatosi
```bash
python manage.py migrate apps
```

### Superuser unutdim
```bash
python manage.py changepassword admin
```

### Database reset qilish
```bash
python manage.py migrate apps zero  # Back to zero
python manage.py migrate             # Re-migrate
python manage.py createsuperuser     # Create new admin
```

## Summa
- Django 4.0+
- Python 3.8+
- SQLite (default)

## Qo'shimcha

Agar bloglar hech bo'lmasa kategoriyalar ko'rsatilmaydi. Faqat bloglar mavjud bo'lganda kategoriyalar ko'rinadi.

## Support
Agar savollaringiz bo'lsa, iltimos yordam so'raning!

---
**Yaratilgan**: 2026 yil
**Tilingi**: O'zbek
