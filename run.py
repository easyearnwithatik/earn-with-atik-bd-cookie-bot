import os
import sys
import subprocess
import threading
import time

# 64-bit check
if '64' not in os.uname().machine:
    sys.exit("[-] Only 64-bit device supported!")

# Auto update
try:
    print("[*] Checking for updates...")
    subprocess.run(["git", "pull"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    print("[+] Update completed!")
except:
    print("[!] Update skipped.")

# Load tool
try:
    import tool
    print("[+] tool loaded successfully!")

    bot = tool.bot
    BOT_TOKEN = tool.BOT_TOKEN

    print(f"[+] Bot is running with token: {BOT_TOKEN[:15]}...")

    def start_bot():
        print("[*] Starting Telegram Bot Polling...")
        bot.polling(none_stop=True)

    bot_thread = threading.Thread(target=start_bot, daemon=True)
    bot_thread.start()

    print("\n" + "="*45)
    print("✅ EASY EARN WITH ATIK Bot is now LIVE!")
    print("✅ Send /start to your bot in Telegram.")
    print("="*45)

    while True:
        time.sleep(10)

except Exception as e:
    print(f"[-] Error: {e}")
