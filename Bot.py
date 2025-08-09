import telebot
import requests
import time
import os

# === SOZLASH ===
BOT_TOKEN = 'Bot_tokenini_kiriting'
REMOVE_BG_API_KEY = 'remove.bg_api_keyini_kiriting'

bot = telebot.TeleBot(BOT_TOKEN)

# === Terminal banner ===
def show_banner():
    os.system("clear")
    red = '\033[91m'
    green = '\033[92m'
    reset = '\033[0m'

    print(f"{red}==============================================={reset}")
    print(f"        {red}🔴 Fonni olib tashlash boti {reset}")
    print(f"        {green}🟢 Rasm qayta ishlash boti {reset}")
    print(f"{red}==============================================={reset}")
    print(f"{green}➡️  Bot ishga tushmoqda...{reset}")
    print(f"{green}➡️  Iltimos kuting...{reset}")
    time.sleep(2)

# === /start komandasi ===
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "👋 *Fonni olib tashlash botiga xush kelibsiz!*\n\n"
        "🖼️ Fonni olib tashlash uchun rasm yuboring."
    )
    bot.send_message(message.chat.id, welcome_text, parse_mode='Markdown')

# === Rasm qayta ishlash ===
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    sent_msg = bot.send_message(message.chat.id, "⏳ Skanerlash boshlanmoqda...")

    for i in range(10, 0, -1):
        try:
            bot.edit_message_text(f"⏳ Skanerlanmoqda... {i}", chat_id=message.chat.id, message_id=sent_msg.message_id)
            time.sleep(1)
        except:
            pass

    bot.edit_message_text("⚙ Fonni olib tashlab rasm yaratilmoqda...", chat_id=message.chat.id, message_id=sent_msg.message_id)

    try:
        file_id = message.photo[-1].file_id
        file_info = bot.get_file(file_id)
        file_url = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_info.file_path}"
        photo_response = requests.get(file_url)

        if photo_response.status_code != 200:
            bot.reply_to(message, "❌ Rasmni yuklab olishda xatolik.")
            return

        remove_response = requests.post(
            'https://api.remove.bg/v1.0/removebg',
            files={'image_file': ('image.jpg', photo_response.content)},
            data={'size': 'auto'},
            headers={'X-Api-Key': REMOVE_BG_API_KEY}
        )

        if remove_response.status_code == 200:
            bot.send_document(
                message.chat.id,
                ("removed.png", remove_response.content),
                caption="✅ Fon muvaffaqiyatli olib tashlandi. PNG fayli yuborildi."
            )
        else:
            bot.reply_to(message, f"❌ remove.bg dan xatolik:\n{remove_response.status_code}\n{remove_response.text}")

    except Exception as e:
        bot.reply_to(message, f"⚠️ Xatolik:\n{str(e)}")

# === Botni ishga tushirish ===
show_banner()
bot.infinity_polling()