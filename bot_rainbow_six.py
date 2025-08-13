import telebot
from telebot import types
import random

# 🔒 ВСТАВЬ СЮДА СВОЙ ТОКЕН
TOKEN = "7966284424:AAHYJCa7qnFeumlGNlg0tx6-5rPUy5cYNMU"
bot = telebot.TeleBot(TOKEN)

# 🟥 Attackers (38)
attack_operators = [
	"Ace", "Amaru", "Ash", "Blackbeard", "Blitz", "Brava", "Buck", "Capitão", "Deimos",
	"Dokkaebi", "Finka", "Flores", "Fuze", "Glaz", "Gridlock", "Grim", "Hibana", "Iana",
	"IQ", "Jackal", "Kali", "Lion", "Maverick", "Montagne", "Nøkk", "Nomad", "Osa", "Ram",
	"Raura", "Sens", "Sledge", "Striker", "Thatcher", "Thermite", "Twitch", "Zofia", "Zero"
]

# 🟦 Defenders (37)
defense_operators = [
	"Alibi", "Aruni", "Azami", "Bandit", "Castle", "Caveira", "Clash", "Doc", "Echo",
	"Ela", "Fenrir", "Frost", "Goyo", "Jäger", "Kaid", "Kapkan", "Lesion", "Maestro",
	"Melusi", "Mira", "Mozzie", "Mute", "Oryx", "Pulse", "Rook", "Sentry", "Skopós",
	"Smoke", "Solis", "Tachanka", "Thorn", "Thunderbird", "Tubarão", "Valkyrie",
	"Vigil", "Wamai", "Warden"
]

@bot.inline_handler(func=lambda query: True)
def inline_query_handler(inline_query):
	text = inline_query.query.strip()
	results = []

	if text == "1":
		char = random.choice(attack_operators)
		msg = f"🎯 Случайный атака: {char}"
		results.append(types.InlineQueryResultArticle(
			id='1',
			title="Случайный атака",
			description="Пикнуть случайную атаку",
			input_message_content=types.InputTextMessageContent(msg)
		))
	elif text == "2":
		char = random.choice(defense_operators)
		msg = f"🛡️ Случайный защитник: {char}"
		results.append(types.InlineQueryResultArticle(
			id='2',
			title="Случайный защитник",
			description="Выбрать случайного защитника",
			input_message_content=types.InputTextMessageContent(msg)
		))

	bot.answer_inline_query(inline_query.id, results, cache_time=1, is_personal=True)

print("Bot is running...")
bot.infinity_polling()
