from datetime import datetime

def admin_error(username: str, error_text: str) -> str:
    return (
         "⚠️ Уведомление для администратора\n\n"
        f"👤 Пользователь: {username}\n"
        f"❌ Ошибка: {error_text}\n"
        f"🕒 Время: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

def admin_notify(username: str, notify_text: str) -> str:
    return (
         "🔔 Уведомление для администратора\n\n"
        f"👤 Пользователь: {username}\n"
        f"ℹ️ Информация: {notify_text}\n"
        f"🕒 Время: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )