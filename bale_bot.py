from balethon import Client
from balethon.objects import ReplyKeyboard, ReplyKeyboardButton

bot = Client("909856325:ANtityURz34ZZ5btDPfo0rCi4n8IMDXHGtE")

CONTACTS = {
    "دبیرخانه": "@mvtconf2026",
    "اسکان": "@PLACEHOLDER_ESKAN",
    "ویرایش مقالات": "@mohanna_mirzaei0",
}

main_menu = ReplyKeyboard(
    [[ReplyKeyboardButton("ارتباط با دبیرخانه")],
     [ReplyKeyboardButton("سوالات اسکان")],
     [ReplyKeyboardButton("سوالات ویرایش مقالات")]],
    resize_keyboard=True
)

@bot.on_message()
async def handle(message):
    text = message.text
    if text in ("/start", "شروع"):
        await message.reply("سلام! یکی از گزینه‌های زیر رو انتخاب کن:", reply_markup=main_menu)
    elif text == "ارتباط با دبیرخانه":
        await message.reply(f"آیدی ارتباط با دبیرخانه:\n{CONTACTS['دبیرخانه']}")
    elif text == "سوالات اسکان":
        await message.reply(f"آیدی ارتباط با سوالات اسکان:\n{CONTACTS['اسکان']}")
    elif text == "سوالات ویرایش مقالات":
        await message.reply(f"آیدی سوالات ویرایش مقالات:\n{CONTACTS['ویرایش مقالات']}")
    else:
        await message.reply("لطفاً یکی از گزینه‌های منو رو انتخاب کن:", reply_markup=main_menu)

bot.run()
EOFcat > bale_bot.py << 'EOF'
from balethon import Client
from balethon.objects import ReplyKeyboard, ReplyKeyboardButton

bot = Client("909856325:ANtityURz34ZZ5btDPfo0rCi4n8IMDXHGtE")

CONTACTS = {
    "دبیرخانه": "@mvtconf2026",
    "اسکان": "@PLACEHOLDER_ESKAN",
    "ویرایش مقالات": "@mohanna_mirzaei0",
}

main_menu = ReplyKeyboard(
    [[ReplyKeyboardButton("ارتباط با دبیرخانه")],
     [ReplyKeyboardButton("سوالات اسکان")],
     [ReplyKeyboardButton("سوالات ویرایش مقالات")]],
    resize_keyboard=True
)

@bot.on_message()
async def handle(message):
    text = message.text
    if text in ("/start", "شروع"):
        await message.reply("سلام! یکی از گزینه‌های زیر رو انتخاب کن:", reply_markup=main_menu)
    elif text == "ارتباط با دبیرخانه":
        await message.reply(f"آیدی ارتباط با دبیرخانه:\n{CONTACTS['دبیرخانه']}")
    elif text == "سوالات اسکان":
        await message.reply(f"آیدی ارتباط با سوالات اسکان:\n{CONTACTS['اسکان']}")
    elif text == "سوالات ویرایش مقالات":
        await message.reply(f"آیدی سوالات ویرایش مقالات:\n{CONTACTS['ویرایش مقالات']}")
    else:
        await message.reply("لطفاً یکی از گزینه‌های منو رو انتخاب کن:", reply_markup=main_menu)

bot.run()
