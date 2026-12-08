# Крестики-нолики на Flask

Учебный проект: игровая логика на Python, шаблон Jinja2 и отдельный CSS-файл с подробными комментариями. JavaScript не используется.

## Структура

```text
app.py
templates/
    index.html
static/
    css/
        style.css
requirements.txt
```

Имена папок важны: Flask по умолчанию ищет шаблоны в `templates`, а CSS и другие статические файлы - в `static`.

## Запуск на Windows в PowerShell

Откройте PowerShell в папке проекта и выполните:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

Затем откройте `http://127.0.0.1:5000`.

Если PowerShell запрещает активацию виртуального окружения, зависимости можно установить без него:

```powershell
py -m pip install -r requirements.txt
py app.py
```
