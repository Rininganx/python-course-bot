"""
Inline-клавиатуры — кликбейтный дизайн с эмодзи.
"""
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

from .config import (
    LESSONS_ORDER, MODULES, COURSES, course_modules, course_lessons, course_of,
)

MOD_ICONS = ["🟢", "🔵", "🟣", "🔴", "🟡", "🟠", "⚪", "💎", "🎧", "🛠", "💼", "🧱", "🔤", "💬", "🎤"]
MOD_NAMES_SHORT = [
    "🔢 Арифметика, строки",
    "🔀 Условия, циклы",
    "📦 Списки, словари",
    "⚡ Функции, ошибки",
    "💾 Файлы, системные",
    "🛠  Службы, ООП",
    "🖼  GUI, интерфейсы",
    "🚀 Боты, фриланс",
    "Старт: профессия и тикеты",
    "Техника: Windows, сети, AD",
    "Работа: резюме и собеседование",
    "Порядок слов",
    "Падежи и формы",
    "Немецкий на работе",
    "Собеседование и B2",
]

LESSON_ICONS = {
    "Арифметика": "🔢",
    "Операторы присваивания": "📝",
    "Переменные и типы данных": "🔤",
    "Ввод и вывод": "⌨",
    "Строки": "💬",
    "Условия": "🔀",
    "Сравнения": "⚖",
    "Цикл for": "🔄",
    "Цикл while": "🔁",
    "break и continue": "⚡",
    "Списки": "📋",
    "Словари": "📖",
    "Кортежи": "🔗",
    "Функции": "🧩",
    "Область видимости": "🎯",
    "Lambda": "λ",
    "try except": "🛡",
    "Работа с файлами": "📄",
    "Модуль os": "📁",
    "subprocess": "⚙",
    "Реестр Windows": "🪟",
    "pip и venv": "📦",
    "psutil": "📊",
    "Службы Windows": "🔧",
    "Планировщик": "📅",
    "Классы и ООП": "🏛",
    "tkinter": "🖥",
    "CustomTkinter": "🎨",
    "Дизайн": "🖌",
    "Многопоточность": "🧵",
    "PyInstaller": "💿",
    "Установщик": "📥",
    "GitHub": "🐙",
    "Веб-скрейпинг": "🕷",
    "Работа с API": "🌐",
    "Telegram боты": "🤖",
    "Базы данных": "🗄",
    "Автоматизация": "🤖",
    "Фриланс": "💰",
    # IT-Support
    "Что такое IT-Support": "🎧",
    "Как учиться": "🧭",
    "Тикеты": "🎫",
    "Диагностика": "🩺",
    "Windows для саппорта": "🪟",
    "Сети": "🌐",
    "Microsoft 365": "📧",
    "Active Directory": "👥",
    "Безопасность": "🛡",
    "PowerShell": "⌨",
    "Резюме": "📄",
    "Где искать работу": "🔎",
    "Собеседование": "🤝",
    "Немецкий IT-словарь": "🇩🇪",
    "План на 8 недель": "🗓",
    # Deutsch
    "Глагол на втором месте": "2️⃣",
    "Deshalb": "➡",
    "Weil, wenn": "🔚",
    "Когда начинаешь с Wenn": "🔁",
    "Der, die, das": "🏷",
    "Дательный падеж": "🎁",
    "Kein или nicht": "🚫",
    "Perfekt": "⏪",
    "IT-слова": "🖥",
    "Телефон с пользователем": "📞",
    "Деловые письма": "✉",
    "McDonald's": "🍔",
    "сленг": "😎",
    "Собеседование по-немецки": "🎤",
    "Konjunktiv": "🌈",
    "Пассив": "⚙",
    "Genitiv": "🔗",
}


def _pct_bar(done: int, total: int, size: int = 6) -> str:
    if total == 0:
        return "." * size
    filled = round(done / total * size)
    return "█" * filled + "░" * (size - filled)


def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("▶  ПРОДОЛЖИТЬ КУРС", callback_data="continue")],
        [InlineKeyboardButton("🔄  Выбрать курс", callback_data="courses")],
        [InlineKeyboardButton("📚  Модули", callback_data="modules"),
         InlineKeyboardButton("📊  Мой прогресс", callback_data="progress")],
        [InlineKeyboardButton("🔖  Закладки", callback_data="bookmarks"),
         InlineKeyboardButton("🎲  Случайный урок", callback_data="random_lesson")],
        [InlineKeyboardButton("🔍  Поиск темы", callback_data="search"),
         InlineKeyboardButton("⚙️  Настройки", callback_data="settings")],
    ])


def courses_keyboard(user_progress: dict, current: str) -> InlineKeyboardMarkup:
    completed = user_progress.get("completed", [])
    buttons = []
    for c in COURSES:
        idxs = course_lessons(c["id"])
        done = sum(1 for i in idxs if i in completed)
        mark = "  ◀ сейчас" if c["id"] == current else ""
        buttons.append([InlineKeyboardButton(
            f"{c['title']}  {_pct_bar(done, len(idxs))}  {done}/{len(idxs)}{mark}",
            callback_data=f"course_{c['id']}",
        )])
    buttons.append([InlineKeyboardButton("◀  Назад", callback_data="back_main")])
    return InlineKeyboardMarkup(buttons)


def modules_keyboard(user_progress: dict, course_id: str = "python") -> InlineKeyboardMarkup:
    completed = user_progress.get("completed", [])
    buttons = [[InlineKeyboardButton("◀  Назад", callback_data="back_main")]]
    for mi in course_modules(course_id):
        mod = MODULES[mi]
        done = sum(1 for i in mod["indices"] if i in completed)
        total = len(mod["indices"])
        bar = _pct_bar(done, total)
        icon = MOD_ICONS[mi] if mi < len(MOD_ICONS) else "📦"
        desc = MOD_NAMES_SHORT[mi] if mi < len(MOD_NAMES_SHORT) else ""
        if done == total:
            tag = " ✓"
        elif done > 0:
            tag = ""
        else:
            tag = ""
        buttons.append([InlineKeyboardButton(
            f"{icon}  {desc}{tag}\n     {bar}  {done}/{total}",
            callback_data=f"module_{mi}"
        )])
    return InlineKeyboardMarkup(buttons)


def _lesson_icon(name: str) -> str:
    for key, icon in LESSON_ICONS.items():
        if key in name:
            return icon
    return "📖"


def module_keyboard(module_idx: int, user_progress: dict) -> InlineKeyboardMarkup:
    mod = MODULES[module_idx]
    completed = user_progress.get("completed", [])
    bookmarks = user_progress.get("bookmarks", [])
    icon = MOD_ICONS[module_idx] if module_idx < len(MOD_ICONS) else "📦"

    buttons = []
    for i, idx in enumerate(mod["indices"]):
        name = LESSONS_ORDER[idx]
        short = name.split(" - ", 1)[1] if " - " in name else name
        num = f"{i + 1:02d}"
        licon = _lesson_icon(short)
        if idx in completed:
            status = "✅"
        elif idx in bookmarks:
            status = "🔖"
        else:
            status = " "
        buttons.append([InlineKeyboardButton(
            f"{status} {licon}  {num}. {short}", callback_data=f"lesson_{idx}"
        )])

    done = sum(1 for i in mod["indices"] if i in completed)
    total = len(mod["indices"])
    pct = int(done / total * 100) if total > 0 else 0
    bar = _pct_bar(done, total)
    footer = f"{icon}  {bar}  {pct}%"
    buttons.append([InlineKeyboardButton(footer, callback_data="noop")])
    buttons.append([InlineKeyboardButton("◀  К модулям", callback_data="modules")])
    return InlineKeyboardMarkup(buttons)


def lessons_keyboard(user_progress: dict) -> InlineKeyboardMarkup:
    buttons = []
    completed = user_progress.get("completed", [])
    for i, name in enumerate(LESSONS_ORDER):
        status = "✅" if i in completed else " "
        short = name.split(" - ", 1)[1] if " - " in name else name
        licon = _lesson_icon(short)
        buttons.append([InlineKeyboardButton(
            f"{status} {licon}  {short}", callback_data=f"lesson_{i}"
        )])
    buttons.append([InlineKeyboardButton("◀  Назад", callback_data="back_main")])
    return InlineKeyboardMarkup(buttons)


def lesson_keyboard(lesson_idx: int, total_sections: int, current_section: int, is_bookmarked: bool = False) -> InlineKeyboardMarkup:
    page = f"{current_section + 1}/{total_sections}"

    # Row 1: page navigation
    nav_row = []
    if current_section > 0:
        nav_row.append(InlineKeyboardButton("◀", callback_data=f"sec_{lesson_idx}_{current_section - 1}"))
    nav_row.append(InlineKeyboardButton(f"📄  {page}", callback_data="noop"))
    if current_section < total_sections - 1:
        nav_row.append(InlineKeyboardButton("▶", callback_data=f"sec_{lesson_idx}_{current_section + 1}"))
    else:
        nav_row.append(InlineKeyboardButton("🎯  Готово", callback_data=f"done_{lesson_idx}"))

    # Row 2: lesson navigation
    lesson_row = []
    order = course_lessons(course_of(lesson_idx))
    pos = order.index(lesson_idx) if lesson_idx in order else -1
    if pos > 0:
        lesson_row.append(InlineKeyboardButton("◀  Предыдущий", callback_data=f"lesson_{order[pos - 1]}"))
    if 0 <= pos < len(order) - 1:
        lesson_row.append(InlineKeyboardButton("Следующий  ▶", callback_data=f"lesson_{order[pos + 1]}"))

    # Row 3: actions
    bm = "🔖  В закладках" if is_bookmarked else "🏷  Закладка"
    actions_row = [
        InlineKeyboardButton(bm, callback_data=f"bmtoggle_{lesson_idx}"),
        InlineKeyboardButton("📋  Шпаргалка", callback_data=f"cheat_{lesson_idx}"),
    ]

    # Row 4: back
    back_row = [InlineKeyboardButton("◀  Модули", callback_data="modules")]

    return InlineKeyboardMarkup([nav_row, lesson_row, actions_row, back_row])
