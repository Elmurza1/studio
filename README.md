<div align="center">

```
██╗████████╗    ██████╗ ██╗   ██╗███╗   ██╗
██║╚══██╔══╝    ██╔══██╗██║   ██║████╗  ██║
██║   ██║█████╗ ██████╔╝██║   ██║██╔██╗ ██║
██║   ██║╚════╝ ██╔══██╗██║   ██║██║╚██╗██║
██║   ██║       ██║  ██║╚██████╔╝██║ ╚████║
╚═╝   ╚═╝       ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝
           S T U D I O
```

**Премиальная цифровая студия · г. Манас, Кыргызстан**

![Status](https://img.shields.io/badge/status-live-brightgreen?style=flat-square)
![Django](https://img.shields.io/badge/backend-Django%205.x-green?style=flat-square&logo=django)
![Python](https://img.shields.io/badge/python-3.12-blue?style=flat-square&logo=python)
![PostgreSQL](https://img.shields.io/badge/database-PostgreSQL-336791?style=flat-square&logo=postgresql)
![License](https://img.shields.io/badge/license-Private-red?style=flat-square)

</div>

---

> Корпоративный сайт **IT-RUN Studio** — премиальный дизайн в стиле «Aurora & Neural Network» с WebGL-фоном и полноценным Django-бэкендом.

---

## 📁 Структура проекта

```
ITRunStudio/
├── 📂 core/               ← Django settings & urls
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── 📂 main/                 ← единственное приложение
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── migrations/
├── 📂 templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── 📂 services/
│   ├── 📂 portfolio/
│   ├── 📂 blog/
│   └── 📂 team/
├── 📂 static/
│   ├── 📂 css/
│   ├── 📂 js/
│   └── 📂 img/
├── 📂 media/
├── manage.py
└── requirements.txt
```

---

## 🖥️ Страницы сайта

| # | Страница | URL |
|---|----------|-----|
| 1 | 🏠 Главная | `/` |
| 2 | 🏢 О студии | `/about/` |
| 3 | 🛠 Услуги | `/services/` |
| 4 | 🛠 Детальная услуги | `/services/<slug>/` |
| 5 | 💼 Кейсы | `/cases/` |
| 6 | 💼 Детальная кейса | `/cases/<slug>/` |
| 7 | 📰 Журнал | `/blog/` |
| 8 | 📰 Детальная статьи | `/blog/<slug>/` |
| 9 | 👥 Команда | `/team/` |
| 10 | 💬 Вакансии | `/vacancies/` |
| 11 | 💬 Детальная вакансии | `/vacancies/<slug>/` |
| 12 | ⚙️ Админ-панель | `/admin/` |

---

## 🎨 Дизайн-система

| Элемент | Значение |
|---------|----------|
| 🔤 Шрифты | Manrope (заголовки) · Inter (тело) |
| 🌑 Тема | Dark mode — акценты на серебре и белом |
| ✨ Эффекты | WebGL Mercury BG · Glassmorphism · Marquee · Scroll-fade |
| 🔷 Иконки | [Phosphor Icons](https://phosphoricons.com/) |
| 🎠 Слайдер | [Swiper.js](https://swiperjs.com/) v11 |

---

## ⚙️ Стек технологий

| Уровень | Технология |
|---------|-----------|
| 🐍 Backend | Python 3.12 + Django 5.x |
| 🗄️ Database | PostgreSQL |
| 🖼️ Медиа | Pillow + Django ImageField |
| 📦 Статика | WhiteNoise |
| 🚀 Деплой | Gunicorn + Nginx |

---

## 🚀 Установка и запуск

```bash
# 1. Клонировать репозиторий
git clone https://github.com/itrun/studio.git
cd studio

# 2. Создать виртуальное окружение
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # Linux/Mac

# 3. Установить зависимости
pip install -r requirements.txt

# 4. Настроить переменные окружения
copy .env.example .env
# Заполнить .env (SECRET_KEY, DATABASE_URL и т.д.)

# 5. Применить миграции
python manage.py migrate

# 6. Загрузить тестовые данные
python manage.py loaddata fixtures/initial_data.json

# 7. Запустить сервер
python manage.py runserver
```

Открыть: **http://localhost:8000**

---

## 📬 Контакты

| | |
|--|--|
| 📧 Email | studio@itrun.kg |
| 📍 Город | г. Манас, Кыргызстан |
| 💬 Соц. сети | Instagram · WhatsApp |

---

<div align="center">

**© 2025 IT-RUN Studio — Эстетика и инженерия.**

</div>
