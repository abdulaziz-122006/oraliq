# ✍️ Mening blogim — Django loyihasi

**Talaba:** Nosirjonov Abdulaziz Abdumalik o‘g‘li

Bu — HTML, CSS, JavaScript va Python (Django) yordamida yozilgan kichik, lekin to'liq ishlaydigan veb-ilova.
Unda **maqolalar**ni qo'shish, ko'rish, tahrirlash, o'chirish, qidirish va **ruknlar** bo'yicha saralash mumkin.

---

## ✨ Imkoniyatlar

- ➕ Yangi maqola qo'shish (forma + tekshirish)
- 📋 Barcha maqolalarni kartochkalar ko'rinishida chiqarish
- 🔍 Nomi bo'yicha qidirish va **rukn** bo'yicha filtrlash
- ✏️ Tahrirlash va 🗑 o'chirish (o'chirishdan oldin so'raydi)
- 🔁 Bir tugma bilan holatni almashtirish: **✓ Chop etilgan / 📝 Qoralama**
- 📊 Statistika: jami maqolalar, chop etilgan, jami ko'rishlar
- 🌙 Tungi rejim (brauzer eslab qoladi)
- 📱 Telefonda ham chiroyli ko'rinadi
- 🛠 Django admin panel

## 🧰 Texnologiyalar

| Texnologiya | Nima uchun ishlatilgan |
|---|---|
| **Python + Django** | Server qismi: model, view, URL, forma, admin |
| **SQLite** | Ma'lumotlar bazasi (alohida o'rnatish shart emas) |
| **HTML** | Sahifalar tuzilishi (Django shablonlari) |
| **CSS** | Dizayn: Flexbox, Grid, o'zgaruvchilar, media query |
| **JavaScript** | Interaktivlik: fetch, hodisalar, localStorage |

---

## 🚀 O'rnatish va ishga tushirish

### 1-qadam. Python o'rnating
[python.org](https://www.python.org/downloads/) saytidan **Python 3.10 yoki undan yangi** versiyani yuklab oling.
Windows'da o'rnatishda **"Add Python to PATH"** belgisini albatta qo'ying!

Tekshirish (terminal / CMD da):
```bash
python --version
```

### 2-qadam. Loyihani oching
ZIP faylni oching va terminalda loyiha papkasiga kiring:
```bash
cd blog_django
```

### 3-qadam. Virtual muhit yarating
```bash
python -m venv venv
```
Faollashtirish:
- **Windows:** `venv\Scripts\activate`
- **macOS / Linux:** `source venv/bin/activate`

Faollashganda qator boshida `(venv)` yozuvi paydo bo'ladi.

### 4-qadam. Django'ni o'rnating
```bash
pip install -r requirements.txt
```

### 5-qadam. Ma'lumotlar bazasini yarating
```bash
python manage.py migrate
```

### 6-qadam. Namuna ma'lumotlarni yuklang
```bash
python manage.py loaddata namuna
```

### 7-qadam. Admin foydalanuvchi yarating
```bash
python manage.py createsuperuser
```
Login va parol so'raydi (parol yozilayotganda ko'rinmaydi — bu normal holat).

### 8-qadam. Serverni ishga tushiring
```bash
python manage.py runserver
```
Brauzerda oching: **http://127.0.0.1:8000/**
Admin panel: **http://127.0.0.1:8000/admin/**

Serverni to'xtatish: `Ctrl + C`

---

## 📁 Loyiha tuzilishi

```
blog_django/
├── manage.py                 ← Django buyruqlarini ishga tushiradi
├── requirements.txt          ← kerakli kutubxonalar ro'yxati
├── config/                   ← loyiha sozlamalari
│   ├── settings.py           ← asosiy sozlamalar (INSTALLED_APPS, til, vaqt)
│   └── urls.py               ← asosiy URL manzillar
└── blog/                      ← bizning ilova
    ├── models.py             ← ma'lumotlar bazasi jadvallari
    ├── forms.py              ← forma va tekshirish (validatsiya)
    ├── views.py              ← sahifalar mantiqi (funksiyalar)
    ├── urls.py               ← ilova manzillari
    ├── admin.py              ← admin panel sozlamalari
    ├── migrations/           ← bazadagi o'zgarishlar tarixi
    ├── fixtures/namuna.json  ← namuna ma'lumotlar
    ├── templates/blog/        ← HTML shablonlar
    │   ├── base.html         ← umumiy qolip (header, footer)
    │   ├── index.html        ← bosh sahifa (ro'yxat)
    │   ├── detail.html       ← bitta yozuv sahifasi
    │   └── form.html         ← qo'shish / tahrirlash formasi
    └── static/blog/           ← statik fayllar
        ├── style.css         ← dizayn
        └── script.js         ← JavaScript
```

## 🌐 Sahifalar (URL manzillar)

| Manzil | View funksiya | Vazifasi |
|---|---|---|
| `/` | `index` | Ro'yxat, qidiruv, filtr |
| `/1/` | `detail` | Bitta yozuvni ko'rish |
| `/add/` | `create` | Yangi qo'shish |
| `/1/edit/` | `update` | Tahrirlash |
| `/1/delete/` | `delete` | O'chirish (POST) |
| `/1/toggle/` | `toggle` | Holatni almashtirish (POST) |
| `/api/stats/` | `stats` | Statistika (JSON) |
| `/admin/` | — | Django admin panel |

---

## 🧠 Kod qanday ishlaydi?

### Ma'lumotlar modeli (`models.py`)
Ikkita model (jadval) bor:

**`Category`** (Rukn) — faqat `name` maydoni.

**`Post`** (Maqola):

| Maydon | Ma'nosi | Turi |
|---|---|---|
| `category` | Rukn | ForeignKey |
| `title` | Sarlavha | CharField |
| `author` | Muallif | CharField |
| `content` | Matn | TextField |
| `views` | Ko'rishlar soni | IntegerField |
| `is_published` | Chop etilganmi | BooleanField |
| `created_at` | Qo'shilgan vaqt | DateTimeField (avtomatik) |

`ForeignKey` — har bir maqola bitta ruknga bog'langanini bildiradi (bir-ko'p bog'lanish).

### So'rov qanday ishlaydi
```
Brauzer → config/urls.py → blog/urls.py → views.py → models.py (baza)
                                              ↓
Brauzer ← HTML sahifa ← templates/blog/*.html ←┘
```

### Forma (`forms.py`)
`ModelForm` modeldagi maydonlardan avtomatik forma yasaydi.
`clean_title` funksiyasi tekshiradi: agar `len(value) < 5` bo'lsa — *"Sarlavha kamida 5 ta belgidan iborat bo'lsin"* xatosi chiqadi.

### View'lar (`views.py`)
- `render()` — shablonni ma'lumot bilan birga HTML qilib qaytaradi
- `redirect()` — boshqa sahifaga yo'naltiradi
- `get_object_or_404()` — yozuv topilmasa 404 sahifa chiqaradi
- `filter(title__icontains=q)` — katta-kichik harfga qaramay qidiradi
- `messages.success()` — "qo'shildi" kabi xabarlarni ko'rsatadi
- `JsonResponse` — JavaScript uchun JSON qaytaradi; `Sum("views")` — jami ko'rishlar

### Shablonlar (`templates/`)
- `{% extends %}` va `{% block %}` — barcha sahifalar `base.html` qolipidan foydalanadi
- `{% for %} ... {% empty %}` — ro'yxatni aylanib chiqish
- `{% if %}` — shart
- `{% url 'detail' post.pk %}` — manzilni nomi bo'yicha yasash
- `{% csrf_token %}` — POST formalarni hujumdan himoya qilish
- `{% static %}` — CSS va JS fayllarni ulash
- Filtrlar: `|date`, `|truncatechars`, `|length`, `|default`, `|linebreaksbr`

### CSS (`style.css`)
- `:root` dagi **o'zgaruvchilar** (`--primary`) — ranglarni bir joyda boshqarish
- **Flexbox** — header, qidiruv formasi, tugmalar
- **Grid** — kartochkalar to'ri (`repeat(auto-fill, minmax(...))`)
- `:hover` va `transition` — animatsiya
- `@media` — telefon ekrani uchun moslashish
- `body.dark` — tungi rejim ranglari

### JavaScript (`script.js`)
1. `setTimeout` — xabarni 3 soniyadan keyin yashiradi
2. `classList.toggle` + `localStorage` — tungi rejim va uni eslab qolish
3. `confirm()` + `event.preventDefault()` — o'chirishdan oldin so'rash
4. `fetch("/api/stats/")` — serverdan JSON olib, statistikani chiqarish
5. `addEventListener("input")` — matndagi belgilar sonini sanash

---

## 🎤 Himoyada tushuntirishga tayyorlaning

1. Django loyihasi (`config`) va ilova (`blog`) farqi nima?
2. `models.py` dagi har bir maydon nima saqlaydi? `ForeignKey` nima?
3. `makemigrations` va `migrate` buyruqlari nima qiladi?
4. Brauzerda `/add/` ochilganda qaysi fayllar ketma-ket ishlaydi?
5. `GET` va `POST` so'rovlarning farqi nima? Qayerlarda ishlatilgan?
6. `{% csrf_token %}` nima uchun kerak?
7. Qidiruv qanday ishlaydi (`request.GET` va `filter`)?
8. `base.html` dan boshqa shablonlar qanday meros oladi?
9. Forma noto'g'ri to'ldirilsa nima bo'ladi? (`clean_title`)
10. CSS'da Flexbox va Grid qayerda ishlatilgan?
11. Tungi rejim qanday ishlaydi va sahifa yangilanganda nega saqlanib qoladi?
12. `fetch` yordamida statistika qanday olinadi? `/api/stats/` nima qaytaradi?
13. Admin panelda yozuv qanday qo'shiladi?

## 💡 Qo'shimcha topshiriqlar (ixtiyoriy)

- Modelga yangi maydon qo'shing va `makemigrations` / `migrate` qiling
- Admin panelga yangi `list_display` ustunini qo'shing
- CSS'da `--primary` rangini o'zgartirib, natijani ko'ring
- Ro'yxatga saralash (masalan, nomi bo'yicha) qo'shing: `order_by()`

---

## ❗ Tez-tez uchraydigan muammolar

| Muammo | Yechim |
|---|---|
| `python` buyrug'i topilmadi | Python'ni qayta o'rnating, **Add to PATH** ni belgilang. Yoki `py` buyrug'ini sinab ko'ring |
| PowerShell'da `activate` ishlamaydi | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` buyrug'ini bajaring yoki CMD'dan foydalaning |
| `No module named django` | Virtual muhit faollashtirilmagan — 3-qadamni qayta bajaring |
| `no such table` xatosi | `python manage.py migrate` buyrug'ini bajaring |
| Port 8000 band | `python manage.py runserver 8080` deb ishga tushiring |
| Dizayn (CSS) chiqmayapti | `settings.py` da `DEBUG = True` ekanini tekshiring, `Ctrl+F5` bosing |
"# oraliq" 
