"""
Шпаргалки IT-Support курса.

Ключ — индекс урока в LESSONS_ORDER (IT-курс начинается с 39).
Текст внутри ``` — без Markdown-разметки, чтобы Telegram не ругался.
"""

IT_CHEATS = {
    39: """*Что такое IT-Support — шпаргалка*
```
1st Level  принять, решить типовое
           (пароль, принтер, Outlook)
2nd Level  сервера, сеть, сложное
3rd Level  архитекторы, разработчики

Зарплата Гамбург (брутто/год):
1st  38–46k €
2nd  48–58k €
Admin 55–72k €

Ищут: техника + общение
      + быстро учишься
```""",
    40: """*Как учиться без мотивации — шпаргалка*
```
Поезд = учёба. Каждый день.
Минимум: 1 урок в день.
Цель держим 8 недель.
Новая идея -> в заметки.
Заявки с 2-й недели.
ИИ = репетитор, не раб:
  объясни как 12-летнему
  дай задачу без ответа
  где я ошибся?
```""",
    41: """*Тикеты — шпаргалка*
```
Статусы:
Neu -> In Bearbeitung ->
Wartet auf Rückmeldung ->
Weitergeleitet -> Gelöst ->
Geschlossen

Приоритет:
Kritisch  стоит вся фирма
Hoch      отдел или шеф
Mittel    один человек
Niedrig   мешает, но терпимо

Застрял 15–20 мин -> эскалируй
Запись: Problem / Ursache /
        Lösung / Ergebnis
```""",
    42: """*Диагностика — шпаргалка*
```
1. Уточнить: что и с каких пор?
2. Простое первым
3. Сузить: у одного или у всех?
4. Решить или эскалировать
5. Записать в тикет

Скучные причины:
перезагрузка, кабель, Wi-Fi,
Caps Lock, место на диске

Вопросы:
Есть ошибка? Скриншот?
Что делали перед этим?
Раньше работало?
```""",
    43: """*Windows для саппорта — шпаргалка*
```
Win+R:
taskmgr      Диспетчер задач
eventvwr     Просмотр событий
services.msc Службы
msinfo32     Сведения о системе
devmgmt.msc  Устройства
compmgmt.msc Управление ПК

sfc /scannow
DISM /Online /Cleanup-Image /RestoreHealth
gpupdate /force
whoami / hostname

Удалённо: Quick Assist,
TeamViewer, AnyDesk, RDP
```""",
    44: """*Сети — шпаргалка*
```
IP       адрес компьютера
DNS      имя сайта -> IP
DHCP     выдаёт IP
Gateway  выход наружу (роутер)

ipconfig /all
ping 8.8.8.8
nslookup google.de
tracert google.de
ipconfig /release + /renew
ipconfig /flushdns

169.254.x.x = нет ответа DHCP
Пинг IP есть, сайтов нет = DNS
Порядок: от ПК наружу
```""",
    45: """*Microsoft 365 — шпаргалка*
```
Почта не идёт:
1. outlook.office.com работает?
2. Offline-режим?
3. Ящик переполнен?

Outlook глючит:
outlook.exe /safe
Новый профиль (Панель -> Почта)

Teams: выйти полностью,
       сброс приложения

OneDrive: красный крест =
  нет синхронизации
Файл пропал -> корзина в браузере

MFA/пароль: сначала проверить
            личность!
```""",
    46: """*Active Directory — шпаргалка*
```
dsa.msc  Пользователи и компьютеры

Сброс пароля:
ПКМ -> Kennwort zurücksetzen
+ сменить при следующем входе

Разблокировка:
Eigenschaften -> Konto ->
Konto entsperren

PowerShell:
Get-ADUser имя -Properties LockedOut
Unlock-ADAccount -Identity имя

Права -> группам, не людям
Перед сбросом -> проверить
                 личность
```""",
    47: """*Безопасность — шпаргалка*
```
Фишинг:
срочность, чужой отправитель,
ссылка не туда, просят пароль,
вложение .zip / .exe

Кликнул:
1. Что сделал? Ввёл пароль?
2. Пароль -> сброс + MFA
3. Вложение -> ПК от сети
4. Сообщить в Security
5. Тикет

Пароль у юзера НЕ спрашиваем
Бэкап 3-2-1
```""",
    48: """*PowerShell — шпаргалка*
```
Глагол-Существительное:
Get- Set- Start- Stop- Restart-

Get-Command *service*
Get-Help Get-Service -Examples

Get-ComputerInfo
Get-Service spooler
Restart-Service spooler
Get-Process | Sort-Object CPU -Descending
Test-Connection google.de
Get-PSDrive C

| = конвейер
Сначала Get, потом Set/Remove
```""",
    49: """*Резюме — шпаргалка*
```
IT в первых 5 строках
1 страница

Вместо "PC-буст":
Fehleranalyse und -behebung
unter Windows 10/11
Neuinstallation und Konfiguration
Hardware-Diagnose und Aufrüstung

Anschreiben, 4 абзаца:
1 позиция + почему фирма *
2 техника
3 клиенты + учёба *
4 старт + встреча
(* менять под вакансию)
```""",
    50: """*Поиск работы — шпаргалка*
```
Каналы:
1 кадровые агентства
2 сайт компании
3 LinkedIn (Open to work)
4 Jobbörse Arbeitsagentur
5 Indeed/StepStone (поиск)

Запросы:
1st Level Support Quereinsteiger
IT-Helpdesk
Service Desk Mitarbeiter

5–10 заявок в неделю
Через 4–5 дней — позвонить
Вести таблицу заявок
```""",
    51: """*Собеседование — шпаргалка*
```
Схема: уточнить -> простое ->
сузить -> решить/эскалировать
-> тикет. Думать вслух!

Не знаешь:
"Das weiß ich nicht genau,
aber ich würde so vorgehen..."

Вопросы в конце:
Wie sieht die Einarbeitung aus?
Welches Ticketsystem nutzen Sie?
Wie viele Tickets pro Tag?
Weiterentwicklung 2nd Level?
```""",
    52: """*Немецкий IT-словарь — шпаргалка*
```
die Störung        сбой
die Fehlermeldung  сообщение об ошибке
neu starten        перезагрузить
einrichten         настроить
weiterleiten       передать дальше
das Konto entsperren
das Passwort zurücksetzen
die Berechtigung   право доступа
der Fernzugriff    удалённый доступ

Was genau funktioniert nicht?
Seit wann besteht das Problem?
Bitte starten Sie den Rechner neu.
Ich leite das weiter.
```""",
    53: """*План на 8 недель — шпаргалка*
```
1 тикеты, диагностика, резюме
2 Windows, Coursera курс 1
3 сети
4 Microsoft 365
5 Active Directory (лаба)
6 безопасность
7 PowerShell, скрипт на GitHub
8 собеседования, 30–50 заявок

Нет ответов -> резюме, каналы
Отказы после разговора ->
  собеседование, немецкий
```""",
}
