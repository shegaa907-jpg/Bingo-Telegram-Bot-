import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, CallbackQueryHandler

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

TOKEN = "8846928035:AAHIazy2DZ9xYVb86zE5jTIf4z9FlnSZxXI"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    welcome_text = (
        f"👋 ሰላም <b>{user.first_name}</b>!\n\n"
        "ወደ <b>Beteseb Bingo</b> እንኳን በደህና መጡ! 🎮\n"
        "እባክዎ ከታች ከሚገኙት አማራጮች አንዱን ይምረጡ፦"
    )
    
    keyboard = [
        [InlineKeyboardButton("🎮 ጨዋታዎች (Games)", callback_data="games"), InlineKeyboardButton("💰 ዎሌት (Wallet)", callback_data="wallet")],
        [InlineKeyboardButton("👤 አካውንት (Profile)", callback_data="profile"), InlineKeyboardButton("📖 ህጎች (Rules)", callback_data="rules")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(welcome_text, parse_mode='HTML', reply_markup=reply_markup)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == "games":
        await query.edit_message_text(
            text="🎲 <b>የሚገኙ የቢንጎ ክፍሎች:</b>\n\n1. <b>ብልጽግና ቢንጎ</b> - 10 ብር\n2. <b>ዕጥፍ ቢንጎ</b> - 30 ብር\n3. <b>ልዕልና ቢንጎ</b> - 50 ብር",
            parse_mode='HTML'
        )
    elif query.data == "wallet":
        await query.edit_message_text(
            text="💰 <b>የእርስዎ የኪስ ቦርሳ (Wallet):</b>\n\nቀሪ ሂሳብ: <b>30.00 ብር</b>\nየቦነስ ሂሳብ: <b>0 ብር</b>\n\n[➕ ገንዘብ ለማስገባት ወይም ለማውጣት ይጫኑ]",
            parse_mode='HTML'
        )
    elif query.data == "profile":
        await query.edit_message_text(
            text="👤 <b>የአካውንት መረጃዎ:</b>\n\nስም: Abeni\nዩዘርናም: @abena_999\nስልክ: 0920474788",
            parse_mode='HTML'
        )
    elif query.data == "rules":
        await query.edit_message_text(
            text="📖 <b>የቢንጎ ጨዋታ ህግ:</b>\n\nጨዋታውን ለማሸነፍ በአንድ መስመር (አግድም፣ ቀጥ ያለ ወይም በሰያፍ) ካርዶችዎ ላይ ያሉትን ቁጥሮች ማመሳሰል ይኖርብዎታል።",
            parse_mode='HTML'
        )

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    
    print("ቦቱ በመሥራት ላይ ይገኛል...")
    application.run_polling()
