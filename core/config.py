"""
Конфигурация бота.

Все константы: токен, пути, список уроков, модули, ID админов.
Читает переменные окружения: TELEGRAM_BOT_TOKEN, ADMIN_IDS.
"""
import os
from pathlib import Path

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
if not BOT_TOKEN:
    raise RuntimeError("Set TELEGRAM_BOT_TOKEN env var!")

BASE_DIR = Path(__file__).resolve().parent.parent
COURSE_DIR = BASE_DIR / "lessons"
DB_FILE = BASE_DIR / "bot.db"

ADMIN_IDS = [int(x) for x in os.environ.get("ADMIN_IDS", "").split(",") if x.strip()]

LESSONS_ORDER = [
    "01 - Арифметика", "02 - Операторы присваивания", "03 - Переменные и типы данных",
    "04 - Ввод и вывод", "05 - Строки", "06 - Условия",
    "07 - Сравнения и булевы операторы", "08 - Цикл for", "09 - Цикл while",
    "10 - break и continue", "11 - Списки", "12 - Словари",
    "13 - Кортежи и множества", "14 - Функции", "15 - Область видимости",
    "16 - Lambda и встроенные функции", "16.5 - try except",
    "17 - Работа с файлами", "18 - Модуль os", "19 - subprocess",
    "20 - Реестр Windows", "20.5 - pip и venv",
    "21 - Процессы и память psutil", "22 - Службы Windows",
    "23 - Планировщик задач", "23.5 - Классы и ООП",
    "24 - Основы GUI tkinter", "25 - CustomTkinter",
    "26 - Дизайн интерфейса", "27 - Многопоточность",
    "28 - PyInstaller", "29 - Установщик", "30 - GitHub и релиз",
    "31 - Веб-скрейпинг", "32 - Работа с API", "33 - Telegram боты",
    "34 - Базы данных", "35 - Автоматизация рутины", "36 - Фриланс и заработок",
    # ── IT-Support (папка lessons/it) ──
    "it/01 - Что такое IT-Support", "it/02 - Как учиться без мотивации",
    "it/03 - Тикеты и уровни поддержки", "it/04 - Диагностика без паники",
    "it/05 - Windows для саппорта", "it/06 - Сети на пальцах",
    "it/07 - Microsoft 365", "it/08 - Active Directory",
    "it/09 - Безопасность", "it/10 - PowerShell для саппорта",
    "it/11 - Резюме и Anschreiben", "it/12 - Где искать работу",
    "it/13 - Собеседование", "it/14 - Немецкий IT-словарь",
    "it/15 - План на 8 недель",
    # ── Deutsch (папка lessons/de) ──
    "de/01 - Глагол на втором месте",
    "de/02 - Deshalb, dann, danach",
    "de/03 - Weil, wenn, dass, ob",
    "de/04 - Когда начинаешь с Wenn",
    "de/05 - Der, die, das",
    "de/06 - Дательный падеж",
    "de/07 - Kein или nicht и большие буквы",
    "de/08 - Perfekt haben или sein",
    "de/09 - IT-слова для работы",
    "de/10 - Телефон с пользователем",
    "de/11 - Деловые письма",
    "de/12 - Немецкий в McDonald's",
    "de/13 - Разговорный немецкий и сленг",
    "de/14 - Собеседование по-немецки",
    "de/15 - Konjunktiv II",
    "de/16 - Пассив",
    "de/17 - Genitiv",
]

MODULES = [
    {"name": "🎯 Основы", "desc": "Арифметика — Строки", "course": "python", "indices": [0, 1, 2, 3, 4]},
    {"name": "🧠 Логика", "desc": "Условия — break/continue", "course": "python", "indices": [5, 6, 7, 8, 9]},
    {"name": "📦 Структуры данных", "desc": "Списки — Кортежи", "course": "python", "indices": [10, 11, 12]},
    {"name": "⚡ Функции", "desc": "Функции — try/except", "course": "python", "indices": [13, 14, 15, 16]},
    {"name": "💻 Система", "desc": "Файлы — pip/venv", "course": "python", "indices": [17, 18, 19, 20, 21]},
    {"name": "🔧 Автоматизация", "desc": "psutil — ООП", "course": "python", "indices": [22, 23, 24, 25]},
    {"name": "🖼 GUI", "desc": "tkinter — PyInstaller", "course": "python", "indices": [26, 27, 28, 29, 30]},
    {"name": "🚀 Продвинутое", "desc": "Веб-скрейпинг — Фриланс", "course": "python", "indices": [31, 32, 33, 34, 35, 36, 37, 38]},
    {"name": "🎧 Старт в IT-Support", "desc": "Профессия, учёба, тикеты", "course": "it", "indices": [39, 40, 41]},
    {"name": "🛠 Техника", "desc": "Диагностика — PowerShell", "course": "it", "indices": [42, 43, 44, 45, 46, 47, 48]},
    {"name": "💼 Работа", "desc": "Резюме — план на 8 недель", "course": "it", "indices": [49, 50, 51, 52, 53]},
    {"name": "🧱 Порядок слов", "desc": "Глагол на 2-м месте — Wenn", "course": "de", "indices": [54, 55, 56, 57]},
    {"name": "🔤 Падежи и формы", "desc": "Артикли, Dativ, kein, Perfekt", "course": "de", "indices": [58, 59, 60, 61]},
    {"name": "💬 Немецкий на работе", "desc": "IT, телефон, письма, McDonald's, сленг", "course": "de", "indices": [62, 63, 64, 65, 66]},
    {"name": "🎤 Собеседование и B2", "desc": "Собеседование, Konjunktiv, Passiv, Genitiv", "course": "de", "indices": [67, 68, 69, 70]},
]


# ── Курсы ──
COURSES = [
    {"id": "python", "title": "🐍 Python", "desc": "От основ до фриланса"},
    {"id": "it", "title": "🎧 IT-Support", "desc": "Путь в 1st Level Support"},
    {"id": "de", "title": "🇩🇪 Deutsch", "desc": "Немецкий для работы: B1 → B2"},
]
COURSE_IDS = [c["id"] for c in COURSES]


def course_info(course_id: str) -> dict:
    for c in COURSES:
        if c["id"] == course_id:
            return c
    return COURSES[0]


def course_modules(course_id: str) -> list[int]:
    """Индексы модулей курса."""
    return [mi for mi, m in enumerate(MODULES) if m.get("course", "python") == course_id]


def course_lessons(course_id: str) -> list[int]:
    """Индексы уроков курса по порядку."""
    out = []
    for mi in course_modules(course_id):
        out.extend(MODULES[mi]["indices"])
    return out


def course_of(lesson_idx: int) -> str:
    for m in MODULES:
        if lesson_idx in m["indices"]:
            return m.get("course", "python")
    return "python"


def lesson_title(name: str) -> str:
    """Имя урока без папки курса: 'it/01 - Сети' -> '01 - Сети'."""
    return name.rsplit("/", 1)[-1]
