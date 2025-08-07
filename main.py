import logging
import asyncio
import platform
from telegram import (
    InlineKeyboardButton,
    ReplyKeyboardMarkup,
    InlineKeyboardMarkup,
    Update
)
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters,
    ContextTypes
)
import menus
from config import BOT_TOKEN


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", 
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    reply_markup = ReplyKeyboardMarkup(menus.MAIN_MENU, resize_keyboard=True)
    await update.message.reply_text("Выберите объект...", reply_markup=reply_markup)


async def handle_reply(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = update.message.text
    if text in menus.SUB_MENU:
        keyboard = menus.SUB_MENU[text]
        reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
        await update.message.reply_text(f"Объект: __{text}__\nВыберите сервер...", reply_markup=reply_markup, parse_mode="Markdown")

    elif text in menus.INLINE_MENU:
        keyboard = menus.INLINE_MENU[text]
        inline_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(f"Сервер: __{text}__\nВыберите действие...", reply_markup=inline_markup, parse_mode="Markdown")
    
    elif text == "Назад":
        reply_markup = ReplyKeyboardMarkup(menus.MAIN_MENU, resize_keyboard=True)
        await update.message.reply_text("Вы вернулись в главное меню", reply_markup=reply_markup)


async def handle_inline(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    data = query.data.split("|")
    action = data[0]
    ip = data[1] if len(data) > 1 else None
    
    if action in menus.CONFIRMATION_MENU:
        text = menus.CONFIRMATION_MENU[action]
        keyboard = [
            [
                InlineKeyboardButton("✅ Да", callback_data=f"confirm_{action}|{ip}"),
                InlineKeyboardButton("❌ Нет", callback_data=f"cancel_{action}")
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(f"{text}\nIP: {ip}", reply_markup=reply_markup, parse_mode="Markdown")
    
    elif action.startswith("confirm_"):
        action = action.split("_", 1)[1]
        await query.edit_message_text(f"Выполняю действие: {action} для {ip}...")
        await execute_action(query, action, ip)
    
    elif action.startswith("cancel_"):
        await query.edit_message_text("Действие отклонено.")
    
    elif action in menus.INLINE_SUB_MENU:
        keyboard = menus.INLINE_SUB_MENU[action]
        inline_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(f"ПО: {action}\nВыберите действие...", reply_markup=inline_markup)
    
    elif action in menus.INLINE_MENU:
        keyboard = menus.INLINE_MENU[action]
        inline_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(f"Сервер: {action}\nВыберите действие...", reply_markup=inline_markup)
    
    else:
        await query.message.reply_text(f"Вы выбрали: {action}\n[функционал в разработке]")


async def execute_action(query, action, ip):
    if action == "ping" and ip:
        result = await ping_server(ip)
        await query.message.reply_text(f"Результат пинга для {ip}: ```\n{result}\n```", parse_mode="Markdown")
    elif action == "restart_server":
        await query.message.reply_text("[Данная функция еще в разработке]")
    elif action == "start_zenon":
        await query.message.reply_text("[Данная функция еще в разработке]")
    elif action == "stop_zenon":
        await query.message.reply_text("[Данная функция еще в разработке]")
    elif action == "restart_zenon":
        await query.message.reply_text("[Данная функция еще в разработке]")
    elif action == "restart_vista":
        await query.message.reply_text("[Данная функция еще в разработке]")
    elif action == "sighup_telegraf":
        await query.message.reply_text("[Данная функция еще в разработке]")
    elif action == "sigkill_alarm_bot":
        await query.message.reply_text("[Данная функция еще в разработке]")


async def ping_server(ip: str) -> str:
    if platform.system().lower() == "windows":
        cmd = ["ping", "-n", "4", ip]
        encoding = "cp866"
    else:
        cmd = ["ping", "-c", "4", ip]
        encoding = "utf-8"

    try:
        process = await asyncio.create_subprocess_exec(
            *cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await process.communicate()

        if stdout:
            return stdout.decode(encoding, errors="ignore")
        if stderr:
            return stderr.decode(encoding, errors="ignore")
    except Exception as e:
        return f"Ошибка при выполнении команды: {e}"
    

def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_reply))
    app.add_handler(CallbackQueryHandler(handle_inline))

    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()