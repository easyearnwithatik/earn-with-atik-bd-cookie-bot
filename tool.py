import telebot
import instaloader
import os
import time
from telebot import types

# --- কনফিগারেশন ---
BOT_TOKEN = '8704429346:AAGQSfZ33JLylJEiseR1C-K3LcWDohc81Ls'
bot = telebot.TeleBot(BOT_TOKEN)
L = instaloader.Instaloader()

BRAND_NAME = "EASY EARN WITH ATIK"
MY_CHANNEL = "https://t.me/easy_earn_with_Atik"

# ইউজার ডেটা রাখার জন্য ডিকশনারি
user_data = {}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f" 🛡 {BRAND_NAME} - Bulk Extractor\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"👋 স্বাগতম!\n\n"
        f"⚡ এখানে এক পাসওয়ার্ড দিয়ে অনেক আইডির কুকি বের করা যায়\n\n"
        f"📌 নিচের বাটন থেকে অপশন সিলেক্ট করুন 👇\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
    )
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = types.KeyboardButton("🔑 Extract Cookies")
    btn2 = types.KeyboardButton("🔄 Restart All")
    btn3 = types.KeyboardButton("📢 Join Channel")
    markup.add(btn1, btn2, btn3)
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    if message.text == "🔑 Extract Cookies":
        msg = bot.send_message(message.chat.id, "👤 আপনার সব Instagram ইউজারনেমগুলো দিন (এক সারিতে বা আলাদা লাইনে):")
        bot.register_next_step_handler(msg, get_usernames)
    
    elif message.text == "📢 Join Channel":
        bot.send_message(message.chat.id, f"আমাদের চ্যানেল: {MY_CHANNEL}")
    
    elif message.text == "🔄 Restart All":
        send_welcome(message)

# ১. ইউজারনেমগুলো নেওয়ার ধাপ
def get_usernames(message):
    chat_id = message.chat.id
    # কমা, স্পেস বা নতুন লাইন যাই হোক—সব আলাদা করে লিস্ট বানাবে
    usernames = message.text.replace(',', ' ').split()
    
    if not usernames:
        bot.send_message(chat_id, "❌ কোনো ইউজারনেম পাওয়া যায়নি। আবার চেষ্টা করুন।")
        return

    user_data[chat_id] = {'usernames': usernames}
    msg = bot.send_message(chat_id, f"🔑 মোট {len(usernames)}টি আইডির জন্য **Common Password** টি দিন:")
    bot.register_next_step_handler(msg, process_bulk_with_one_pass)

# ২. এক পাসওয়ার্ড দিয়ে সব আইডি প্রসেস করার ধাপ
def process_bulk_with_one_pass(message):
    chat_id = message.chat.id
    password = message.text.strip()
    usernames = user_data[chat_id]['usernames']
    
    bot.send_message(chat_id, f"🚀 কাজ শুরু হচ্ছে... দয়া করে অপেক্ষা করুন।")
    
    success = 0
    fail = 0

    for user in usernames:
        user = user.strip()
        try:
            # প্রতিবার নতুন লোডার (ব্লক এড়াতে)
            loader = instaloader.Instaloader()
            loader.login(user, password)
            
            session_file = f"session_{user}"
            loader.save_session_to_file(filename=session_file)
            
            with open(session_file, 'rb') as f:
                bot.send_document(chat_id, f, caption=f"✅ সফল: {user}\n🔥 By: {BRAND_NAME}")
            
            os.remove(session_file)
            success += 1
            time.sleep(4) # সেফটির জন্য ৪ সেকেন্ড বিরতি
            
        except Exception as e:
            bot.send_message(chat_id, f"❌ ব্যর্থ: {user}\nকারণ: আইডি লক বা ভুল পাসওয়ার্ড")
            fail += 1
            time.sleep(2)

    bot.send_message(chat_id, f"🏁 কাজ শেষ!\n✅ সফল: {success}\n❌ ব্যর্থ: {fail}")
    if chat_id in user_data: del user_data[chat_id]

bot.polling(none_stop=True)
