<div align="center">

# Schedule Bot
*Telegram бот для просмотра своего расписания. Имеет функции отправки расписания на неделю и его просмотра в двух режимах.*

</div>

## Локальный запуск (Windows / PowerShell)

1. Установи Python 3.10 или новее.
2. Создай виртуальное окружение и установи зависимости:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. Создай `.env` и добавь свой токен Телеграм бота:

   ```
   BOT_TOKEN=YOUR_TOKEN
   ```

   Замени `YOUR_TOKEN` на токен своего тг бота. Его можно получить в @BotFather.

4. Запусти бота из директории проекта:

   ```powershell
   .\.venv\Scripts\python.exe main.py
   ```